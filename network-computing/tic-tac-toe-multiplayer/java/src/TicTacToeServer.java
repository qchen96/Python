import java.io.BufferedInputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.DatagramPacket;
import java.net.DatagramSocket;
import java.net.InetAddress;
import java.net.InetSocketAddress;
import java.net.ServerSocket;
import java.net.Socket;
import java.net.SocketTimeoutException;
import java.nio.charset.StandardCharsets;
import java.time.LocalTime;
import java.time.format.DateTimeFormatter;
import java.util.Arrays;
import java.util.Map;
import java.util.concurrent.atomic.AtomicInteger;

/**
 * TTT/1 Tic-Tac-Toe server (Java, JDK 17+, no libraries).
 *
 *   java -cp out TicTacToeServer
 *   java -cp out TicTacToeServer --port 6000 --name "Room 2" --no-discovery
 *
 * Same design as python/server.py: one thread per client, plus one thread
 * that answers UDP discovery. `synchronized` plays the role of Python's
 * `with self.lock:`.
 */
public class TicTacToeServer {
    static final int HELLO_TIMEOUT_MS = 30_000;

    // command-line options (defaults)
    static String bindHost = "0.0.0.0";
    static int port = Protocol.DEFAULT_TCP_PORT;
    static String serverName = "Tic-Tac-Toe Java server";
    static int discoveryPort = Protocol.DEFAULT_DISCOVERY_PORT;
    static boolean discoveryEnabled = true;
    static int idleTimeoutMs = 300_000;

    static void log(String fmt, Object... args) {
        String time = LocalTime.now().format(DateTimeFormatter.ofPattern("HH:mm:ss"));
        System.out.println(time + " " + Thread.currentThread().getName() + " " + String.format(fmt, args));
    }

    // ===================================================================== Player
    static class Player {
        final Socket socket;
        final OutputStream out;
        String name = "?";
        char mark;                       // 'X' or 'O' once in a game
        volatile Game game;              // volatile: written by another thread (the pairing one)

        Player(Socket socket) throws IOException {
            this.socket = socket;
            this.out = socket.getOutputStream();
        }

        /** synchronized = only one thread at a time may write to this socket. */
        synchronized void send(Map<String, Object> message) {
            try {
                Protocol.send(out, message);
            } catch (IOException e) {
                // the client is gone; its own handler thread will clean up
            }
        }

        @Override public String toString() {
            return name + "@" + socket.getInetAddress().getHostAddress() + ":" + socket.getPort();
        }
    }

    // ======================================================================= Game
    static class Game {
        static final AtomicInteger NEXT_ID = new AtomicInteger(1);
        final int id = NEXT_ID.getAndIncrement();
        final char[] board = new char[9];
        final Player x, o;
        char turn = 'X';
        boolean over = false;

        Game(Player x, Player o) {
            Arrays.fill(board, Protocol.EMPTY);
            this.x = x;
            this.o = o;
            x.mark = 'X';
            o.mark = 'O';
            x.game = this;
            o.game = this;
        }

        Player opponent(Player p) { return p == x ? o : x; }

        private void broadcast(Map<String, Object> m) { x.send(m); o.send(m); }

        private Map<String, Object> state() {
            return Protocol.msg("STATE", "board", new String(board), "turn", String.valueOf(turn));
        }

        void start() {
            x.send(Protocol.msg("START", "game", id, "mark", "X", "opponent", o.name));
            o.send(Protocol.msg("START", "game", id, "mark", "O", "opponent", x.name));
            broadcast(state());
            log("game %d started: X=%s O=%s", id, x, o);
        }

        /** synchronized on the Game: one move at a time per game. */
        synchronized void move(Player p, Object cellValue) {
            if (over) { p.send(Protocol.error("the game is over")); return; }
            if (p.mark != turn) { p.send(Protocol.error("it is not your turn")); return; }
            // Our JSON parser gives Long for integers; 4.0, "4", true are rejected.
            if (!(cellValue instanceof Long cellLong) || cellLong < 0 || cellLong > 8) {
                p.send(Protocol.error("cell must be an integer from 0 to 8"));
                return;
            }
            int cell = cellLong.intValue();
            if (board[cell] != Protocol.EMPTY) {
                p.send(Protocol.error("cell " + cell + " is already taken"));
                return;
            }
            board[cell] = p.mark;
            char w = Protocol.winner(board);
            if (w != Protocol.EMPTY) finish(String.valueOf(w), "win");
            else if (new String(board).indexOf(Protocol.EMPTY) < 0) finish(null, "draw");
            else {
                turn = (turn == 'X') ? 'O' : 'X';
                broadcast(state());
            }
        }

        synchronized boolean isOver() { return over; }

        synchronized void playerLeft(Player p) {
            if (over) return;
            over = true;
            Player survivor = opponent(p);
            survivor.send(Protocol.msg("GAME_OVER", "winner", String.valueOf(survivor.mark),
                    "reason", "opponent_left", "board", new String(board)));
            log("game %d: %s left; %s wins by default", id, p, survivor);
        }

        private void finish(String winner, String reason) {   // caller holds the lock
            over = true;
            broadcast(Protocol.msg("GAME_OVER", "winner", winner, "reason", reason, "board", new String(board)));
            log("game %d over: %s (%s)", id, winner == null ? "draw" : winner, reason);
        }
    }

    // ====================================================================== Lobby
    static class Lobby {
        private Player waiting = null;

        void join(Player p) {
            Game game;
            synchronized (this) {
                if (waiting == null) {
                    waiting = p;
                    p.send(Protocol.msg("WAITING"));   // inside the lock: START cannot overtake it
                    return;
                }
                game = new Game(waiting, p);           // the earlier player is X
                waiting = null;
            }
            game.start();
        }

        synchronized void leave(Player p) {
            if (waiting == p) waiting = null;
        }
    }

    static String cleanName(Object raw) {
        StringBuilder sb = new StringBuilder();
        String s = raw == null ? "" : raw.toString();
        for (char c : s.toCharArray()) if (!Character.isISOControl(c)) sb.append(c);
        String name = sb.toString().strip();
        if (name.length() > 20) name = name.substring(0, 20);
        return name.isEmpty() ? "anonymous" : name;
    }

    // ============================================================ ClientHandler
    /** Runs in its own thread, one per client. */
    static void handleClient(Socket socket, Lobby lobby) {
        Player player = null;
        // Not try-with-resources: that would close the socket *before* the catch
        // blocks run, and they still want to send an ERROR message.
        try {
            player = new Player(socket);
            InputStream in = new BufferedInputStream(socket.getInputStream());
            log("connection from %s:%d", socket.getInetAddress().getHostAddress(), socket.getPort());

            // --- handshake ---
            socket.setSoTimeout(HELLO_TIMEOUT_MS);
            Map<String, Object> m = Protocol.read(in);
            if (m == null) return;
            if (!"HELLO".equals(m.get("type"))) { player.send(Protocol.error("first message must be HELLO")); return; }
            if (!Long.valueOf(Protocol.VERSION).equals(m.get("version"))) {
                player.send(Protocol.error("unsupported version; this server speaks version " + Protocol.VERSION));
                return;
            }
            player.name = cleanName(m.get("name"));
            player.send(Protocol.msg("WELCOME", "server", serverName, "version", Protocol.VERSION));
            socket.setSoTimeout(idleTimeoutMs);
            lobby.join(player);

            // --- main loop ---
            while (true) {
                m = Protocol.read(in);
                if (m == null) break;                           // client closed the connection
                String type = (String) m.get("type");
                switch (type) {
                    case "MOVE" -> {
                        Game g = player.game;
                        if (g == null) player.send(Protocol.error("you are not in a game yet"));
                        else g.move(player, m.get("cell"));
                    }
                    case "QUIT" -> { return; }                  // finally-block cleans up
                    case "HELLO" -> player.send(Protocol.error("HELLO was already received"));
                    default -> player.send(Protocol.error("unknown message type '" + type + "'"));
                }
                if (player.game != null && player.game.isOver()) break;   // close after GAME_OVER
            }
        } catch (SocketTimeoutException e) {
            if (player != null) player.send(Protocol.error("timed out waiting for your message"));
        } catch (Protocol.ProtocolException e) {
            log("protocol error from %s: %s", player, e.getMessage());
            if (player != null) player.send(Protocol.error(e.getMessage()));
        } catch (IOException e) {
            log("connection error with %s: %s", player, e.getMessage());
        } finally {
            if (player != null) {
                lobby.leave(player);
                if (player.game != null) player.game.playerLeft(player);
                log("disconnected %s", player);
            }
            try { socket.close(); } catch (IOException ignored) { }
        }
    }

    // ======================================================= DiscoveryResponder
    static void discoveryResponder() {
        DatagramSocket udp;
        try {
            udp = new DatagramSocket(discoveryPort);    // all interfaces
        } catch (IOException e) {
            log("discovery disabled: cannot bind UDP port %d (%s)", discoveryPort, e.getMessage());
            return;
        }
        log("discovery: answering on UDP port %d", discoveryPort);
        byte[] reply = Json.stringify(Protocol.msg("SERVER_INFO", "name", serverName, "tcp_port", port,
                "version", Protocol.VERSION)).getBytes(StandardCharsets.UTF_8);
        byte[] buf = new byte[2048];
        while (true) {
            try {
                DatagramPacket packet = new DatagramPacket(buf, buf.length);
                udp.receive(packet);
                Object req = Json.parse(new String(packet.getData(), 0, packet.getLength(), StandardCharsets.UTF_8));
                if (req instanceof Map<?, ?> r && "DISCOVER".equals(r.get("type"))) {
                    udp.send(new DatagramPacket(reply, reply.length, packet.getSocketAddress()));
                    log("discovery: answered %s", packet.getSocketAddress());
                }
            } catch (IllegalArgumentException | IOException e) {
                // junk datagram or transient error: keep serving
            }
        }
    }

    // ======================================================================= main
    public static void main(String[] args) throws IOException {
        for (int i = 0; i < args.length; i++) {
            switch (args[i]) {
                case "--host" -> bindHost = args[++i];
                case "--port" -> port = Integer.parseInt(args[++i]);
                case "--name" -> serverName = args[++i];
                case "--discovery-port" -> discoveryPort = Integer.parseInt(args[++i]);
                case "--no-discovery" -> discoveryEnabled = false;
                case "--idle-timeout" -> idleTimeoutMs = (int) (Double.parseDouble(args[++i]) * 1000);
                default -> {
                    System.out.println("usage: java TicTacToeServer [--host IP] [--port N] [--name NAME]"
                            + " [--discovery-port N] [--no-discovery] [--idle-timeout SECONDS]");
                    return;
                }
            }
        }
        Thread.currentThread().setName("main");
        try (ServerSocket listener = new ServerSocket()) {
            listener.bind(new InetSocketAddress(InetAddress.getByName(bindHost), port));
            log("Listening on TCP %s:%d as '%s'", bindHost, port, serverName);
            if (discoveryEnabled) {
                Thread t = new Thread(TicTacToeServer::discoveryResponder, "discovery");
                t.setDaemon(true);
                t.start();
            }
            Lobby lobby = new Lobby();
            while (true) {
                Socket s = listener.accept();
                Thread t = new Thread(() -> handleClient(s, lobby),
                        "client-" + s.getInetAddress().getHostAddress() + ":" + s.getPort());
                t.setDaemon(true);
                t.start();
            }
        }
    }
}
