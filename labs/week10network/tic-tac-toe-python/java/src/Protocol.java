import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.DatagramPacket;
import java.net.DatagramSocket;
import java.net.InetAddress;
import java.net.SocketTimeoutException;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

/**
 * Shared code for the TTT/1 protocol (see ../PROTOCOL.md).
 * This is the Java twin of python/ttt_protocol.py.
 */
public final class Protocol {
    private Protocol() {}

    public static final int VERSION = 1;
    public static final int DEFAULT_TCP_PORT = 5612;
    public static final int DEFAULT_DISCOVERY_PORT = 5613;
    public static final int MAX_LINE = 4096;
    public static final char EMPTY = '.';
    public static final int[][] WIN_LINES = {
        {0, 1, 2}, {3, 4, 5}, {6, 7, 8},   // rows
        {0, 3, 6}, {1, 4, 7}, {2, 5, 8},   // columns
        {0, 4, 8}, {2, 4, 6}               // diagonals
    };

    /** The peer sent something that is not a valid TTT/1 message. */
    public static class ProtocolException extends IOException {
        public ProtocolException(String msg) { super(msg); }
    }

    /** Build a message: msg("MOVE", "cell", 4) -> {"type":"MOVE","cell":4}. */
    public static Map<String, Object> msg(String type, Object... keyValues) {
        Map<String, Object> m = new LinkedHashMap<>();
        m.put("type", type);
        for (int i = 0; i + 1 < keyValues.length; i += 2) m.put((String) keyValues[i], keyValues[i + 1]);
        return m;
    }

    public static Map<String, Object> error(String text) {
        return msg("ERROR", "message", text);
    }

    // ------------------------------------------------------------ framing

    /** Send one message: JSON text + "\n", encoded as UTF-8. */
    public static void send(OutputStream out, Map<String, Object> message) throws IOException {
        out.write((Json.stringify(message) + "\n").getBytes(StandardCharsets.UTF_8));
        out.flush();
    }

    /**
     * Read the next message, or return null if the peer closed the connection.
     * Reads bytes up to '\n' (like Python's LineReader). `in` should be a
     * BufferedInputStream so that reading one byte at a time is cheap.
     */
    @SuppressWarnings("unchecked")
    public static Map<String, Object> read(InputStream in) throws IOException {
        while (true) {
            ByteArrayOutputStream line = new ByteArrayOutputStream();
            while (true) {
                int b = in.read();
                if (b == -1) return null;                  // EOF: peer closed
                if (b == '\n') break;
                if (line.size() >= MAX_LINE) throw new ProtocolException("line too long");
                line.write(b);
            }
            String text = line.toString(StandardCharsets.UTF_8).strip();   // also drops '\r'
            if (text.isEmpty()) continue;                  // ignore blank lines
            Object parsed;
            try {
                parsed = Json.parse(text);
            } catch (IllegalArgumentException e) {
                throw new ProtocolException("not valid JSON: " + e.getMessage());
            }
            if (!(parsed instanceof Map) || !(((Map<String, Object>) parsed).get("type") instanceof String)) {
                throw new ProtocolException("each message must be a JSON object with a string 'type' field");
            }
            return (Map<String, Object>) parsed;
        }
    }

    // ------------------------------------------------------------ game rules

    /** 'X' or 'O' if that player has three in a row, otherwise EMPTY. */
    public static char winner(char[] board) {
        for (int[] line : WIN_LINES) {
            char a = board[line[0]];
            if (a != EMPTY && a == board[line[1]] && a == board[line[2]]) return a;
        }
        return EMPTY;
    }

    /** Pretty text board; empty cells show the number (1-9) a human types. */
    public static String render(String board) {
        StringBuilder sb = new StringBuilder();
        for (int r = 0; r < 9; r += 3) {
            if (r > 0) sb.append("\n---+---+---\n");
            for (int c = r; c < r + 3; c++) {
                char ch = board.charAt(c);
                sb.append(' ').append(ch == EMPTY ? (char) ('1' + c) : ch).append(' ');
                if (c < r + 2) sb.append('|');
            }
        }
        return sb.toString();
    }

    // ------------------------------------------------------------ discovery

    /** One server that answered a DISCOVER broadcast. */
    public record ServerInfo(String host, int port, String name) {}

    /** Broadcast DISCOVER on UDP and collect SERVER_INFO replies for `timeoutMs`. */
    public static List<ServerInfo> discover(int discoveryPort, int timeoutMs, String broadcastAddr) throws IOException {
        byte[] request = Json.stringify(msg("DISCOVER", "version", VERSION)).getBytes(StandardCharsets.UTF_8);
        List<ServerInfo> found = new ArrayList<>();
        try (DatagramSocket udp = new DatagramSocket()) {
            udp.setBroadcast(true);
            for (String target : new String[] {broadcastAddr, "127.0.0.1"}) {
                try {
                    udp.send(new DatagramPacket(request, request.length, InetAddress.getByName(target), discoveryPort));
                } catch (IOException e) {
                    // no route for broadcast, etc.: try the next target
                }
            }
            long deadline = System.currentTimeMillis() + timeoutMs;
            byte[] buf = new byte[2048];
            while (true) {
                long remaining = deadline - System.currentTimeMillis();
                if (remaining <= 0) break;
                udp.setSoTimeout((int) remaining);
                DatagramPacket packet = new DatagramPacket(buf, buf.length);
                try {
                    udp.receive(packet);
                } catch (SocketTimeoutException e) {
                    break;
                } catch (IOException e) {
                    continue;   // e.g. ICMP port unreachable reported on Windows
                }
                try {
                    Object parsed = Json.parse(new String(packet.getData(), 0, packet.getLength(), StandardCharsets.UTF_8));
                    if (!(parsed instanceof Map<?, ?> info) || !"SERVER_INFO".equals(info.get("type"))) continue;
                    int port = info.get("tcp_port") instanceof Long p ? p.intValue() : DEFAULT_TCP_PORT;
                    String name = String.valueOf(info.get("name"));
                    String host = packet.getAddress().getHostAddress();   // reply's source IP
                    boolean dup = found.stream().anyMatch(s -> s.name().equals(name) && s.port() == port);
                    if (!dup) found.add(new ServerInfo(host, port, name));
                } catch (IllegalArgumentException e) {
                    // junk datagram: ignore
                }
            }
        }
        return found;
    }
}
