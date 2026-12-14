import java.io.BufferedInputStream;
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.io.OutputStream;
import java.net.ConnectException;
import java.net.InetSocketAddress;
import java.net.Socket;
import java.net.SocketTimeoutException;
import java.util.ArrayDeque;
import java.util.Deque;
import java.util.List;
import java.util.Map;

/**
 * TTT/1 Tic-Tac-Toe terminal client (Java, JDK 17+, no libraries).
 * The Java twin of python/client.py, with the same command-line options.
 *
 *   java -cp out TicTacToeClient                      (discover a server on the LAN)
 *   java -cp out TicTacToeClient --host 192.168.1.20  (connect to a known server)
 *   java -cp out TicTacToeClient --list
 *   java -cp out TicTacToeClient --bot
 */
public class TicTacToeClient {
    static String host = null;
    static int port = Protocol.DEFAULT_TCP_PORT;
    static String name = "Java player";
    static int discoveryPort = Protocol.DEFAULT_DISCOVERY_PORT;
    static boolean listOnly = false;
    static boolean bot = false;
    static final Deque<Integer> script = new ArrayDeque<>();
    static double delaySeconds = 0;
    static final BufferedReader keyboard = new BufferedReader(new InputStreamReader(System.in));

    /** Next move: scripted, automatic (first free cell), or typed by a human. -1 = quit. */
    static int choose(String board) throws IOException {
        if (bot) {
            try { Thread.sleep((long) (delaySeconds * 1000)); } catch (InterruptedException ignored) { }
            if (!script.isEmpty()) return script.poll();
            return board.indexOf(Protocol.EMPTY);
        }
        while (true) {
            System.out.print("Your move (1-9, q to quit): ");
            System.out.flush();
            String text = keyboard.readLine();
            if (text == null) return -1;                 // end of input
            text = text.strip().toLowerCase();
            if (text.equals("q")) return -1;
            if (text.matches("[1-9]")) {
                int cell = Integer.parseInt(text) - 1;
                if (board.charAt(cell) == Protocol.EMPTY) return cell;
                System.out.println("That cell is taken.");
            } else {
                System.out.println("Please type a number from 1 to 9.");
            }
        }
    }

    /** Sends a MOVE (or QUIT). Returns false if the user quit. */
    static boolean makeMove(OutputStream out, String board) throws IOException {
        int cell = choose(board);
        if (cell < 0) {
            Protocol.send(out, Protocol.msg("QUIT"));
            System.out.println("You quit.");
            return false;
        }
        Protocol.send(out, Protocol.msg("MOVE", "cell", cell));
        return true;
    }

    static void play(Socket socket) throws IOException {
        InputStream in = new BufferedInputStream(socket.getInputStream());
        OutputStream out = socket.getOutputStream();
        Protocol.send(out, Protocol.msg("HELLO", "name", name, "version", Protocol.VERSION));
        String myMark = null;
        String board = ".........";
        boolean myTurn = false;

        while (true) {
            Map<String, Object> m = Protocol.read(in);
            if (m == null) {
                System.out.println("The server closed the connection.");
                return;
            }
            switch ((String) m.get("type")) {
                case "WELCOME" -> System.out.println("Connected to " + m.get("server") + ".");
                case "WAITING" -> System.out.println("Waiting for an opponent...");
                case "START" -> {
                    myMark = (String) m.get("mark");
                    System.out.println("Game " + m.get("game") + " started. You are " + myMark
                            + "; your opponent is " + m.get("opponent") + ".");
                }
                case "STATE" -> {
                    board = (String) m.get("board");
                    System.out.println("\n" + Protocol.render(board) + "\n");
                    myTurn = m.get("turn").equals(myMark);
                    if (myTurn) {
                        if (!makeMove(out, board)) return;
                    } else {
                        System.out.println("Waiting for " + m.get("turn") + " to move...");
                    }
                }
                case "ERROR" -> {
                    System.out.println("Server says: " + m.get("message"));
                    if (myTurn && !makeMove(out, board)) return;    // our move was rejected: try again
                }
                case "GAME_OVER" -> {
                    System.out.println("\n" + Protocol.render((String) m.get("board")) + "\n");
                    String reason = (String) m.get("reason");
                    Object winner = m.get("winner");
                    String result;
                    if (reason.equals("draw")) {
                        result = "DRAW";
                        System.out.println("It's a draw.");
                    } else if (winner != null && winner.equals(myMark)) {
                        result = "WIN";
                        System.out.println(reason.equals("opponent_left") ? "Your opponent left. You win!" : "You win!");
                    } else {
                        result = "LOSE";
                        System.out.println("You lose.");
                    }
                    System.out.println("RESULT: " + result + " (" + reason + ")");
                    return;
                }
                default -> { }   // unknown types are ignored (forward compatibility)
            }
        }
    }

    public static void main(String[] args) throws IOException {
        for (int i = 0; i < args.length; i++) {
            switch (args[i]) {
                case "--host" -> host = args[++i];
                case "--port" -> port = Integer.parseInt(args[++i]);
                case "--name" -> name = args[++i];
                case "--discovery-port" -> discoveryPort = Integer.parseInt(args[++i]);
                case "--list" -> listOnly = true;
                case "--bot" -> bot = true;
                case "--moves" -> {
                    bot = true;
                    for (String s : args[++i].split(",")) if (!s.isBlank()) script.add(Integer.parseInt(s.strip()));
                }
                case "--delay" -> delaySeconds = Double.parseDouble(args[++i]);
                default -> {
                    System.out.println("usage: java TicTacToeClient [--host IP] [--port N] [--name NAME]"
                            + " [--discovery-port N] [--list] [--bot] [--moves 4,0,8] [--delay SECONDS]");
                    return;
                }
            }
        }

        if (host == null) {
            System.out.println("Looking for servers (UDP broadcast to port " + discoveryPort + ")...");
            List<Protocol.ServerInfo> servers = Protocol.discover(discoveryPort, 1500, "255.255.255.255");
            if (servers.isEmpty()) {
                System.out.println("No server answered. Start one, or use --host IP --port PORT.");
                System.exit(1);
            }
            for (int i = 0; i < servers.size(); i++) {
                Protocol.ServerInfo s = servers.get(i);
                System.out.println("  [" + (i + 1) + "] " + s.name() + " at " + s.host() + ":" + s.port());
            }
            if (listOnly) return;
            Protocol.ServerInfo chosen = servers.get(0);
            System.out.println("Using " + chosen.name() + " at " + chosen.host() + ":" + chosen.port());
            host = chosen.host();
            port = chosen.port();
        }

        try (Socket socket = new Socket()) {
            socket.connect(new InetSocketAddress(host, port), 10_000);   // TCP 3-way handshake
            play(socket);
        } catch (ConnectException e) {
            System.out.println("Connection refused: nothing is listening on " + host + ":" + port + ".");
            System.exit(2);
        } catch (SocketTimeoutException e) {
            System.out.println("Timed out connecting to " + host + ":" + port + " (firewall? wrong IP?).");
            System.exit(2);
        } catch (IOException e) {
            System.out.println("Network error: " + e.getMessage());
            System.exit(2);
        }
    }
}
