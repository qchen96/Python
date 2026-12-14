// Area client in Java: the same program as area_client.py, with the same options.
// It works with either server (AreaServer.java or area_server.py).
//
//     java -cp java/out AreaClient                         type radii; server on this computer
//     java -cp java/out AreaClient --host 192.168.1.23     server on another computer
//     java -cp java/out AreaClient --radius 1 2.5 10       send these radii, then exit
//     java -cp java/out AreaClient --mode per-request      a NEW connection for every radius

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.OutputStream;
import java.net.ConnectException;
import java.net.InetSocketAddress;
import java.net.Socket;
import java.net.SocketTimeoutException;
import java.net.UnknownHostException;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.Iterator;
import java.util.List;
import java.util.NoSuchElementException;
import java.util.Scanner;

public class AreaClient {
    static String host = "127.0.0.1";
    static int port = 8000;
    static String mode = "session";
    static double timeout = 10;
    static List<String> radii = new ArrayList<>();

    /** One open connection: the socket plus a line reader and a byte writer. */
    record Connection(Socket socket, BufferedReader in, OutputStream out) {
        void send(String line) throws IOException {
            out.write((line + "\n").getBytes(StandardCharsets.UTF_8));
            out.flush();
        }
    }

    /** socket() + connect(), with a time limit for connecting and for every read. */
    static Connection connect() throws IOException {
        Socket sock = new Socket();
        int ms = (int) (timeout * 1000);
        sock.connect(new InetSocketAddress(host, port), ms);   // also looks up host names
        sock.setSoTimeout(ms);
        System.out.println("[connected: this client is " + sock.getLocalAddress().getHostAddress()
                + " port " + sock.getLocalPort() + ", the server is "
                + sock.getInetAddress().getHostAddress() + " port " + sock.getPort() + "]");
        BufferedReader in = new BufferedReader(
                new InputStreamReader(sock.getInputStream(), StandardCharsets.UTF_8));
        return new Connection(sock, in, sock.getOutputStream());
    }

    /** Send one request line and read one reply line. */
    static void ask(Connection c, String radius) throws IOException {
        c.send(radius);
        String reply = c.in().readLine();
        if (reply == null || reply.isBlank()) {
            throw new IOException("the server closed the connection");
        }
        reply = reply.trim();
        if (reply.startsWith("ERROR")) {
            System.out.println("radius '" + radius + "': server says " + reply);
        } else {
            System.out.println("radius " + radius + " -> area " + reply);
        }
    }

    /** What the user types, until they type q or end the input (Ctrl+Z / Ctrl+D). */
    static Iterator<String> typedRadii() {
        Scanner keyboard = new Scanner(System.in);
        return new Iterator<>() {
            String next;

            public boolean hasNext() {
                while (next == null) {
                    System.out.print("Radius (q to quit): ");
                    System.out.flush();
                    if (!keyboard.hasNextLine()) {
                        return false;
                    }
                    String text = keyboard.nextLine().trim();
                    if (text.equalsIgnoreCase("q") || text.equalsIgnoreCase("quit")) {
                        return false;
                    }
                    if (!text.isEmpty()) {
                        next = text;
                    }
                }
                return true;
            }

            public String next() {
                if (!hasNext()) {
                    throw new NoSuchElementException();
                }
                String r = next;
                next = null;
                return r;
            }
        };
    }

    /** One connection for all requests. */
    static void runSession(Iterator<String> input) throws IOException {
        Connection c = connect();
        try (Socket s = c.socket()) {
            while (input.hasNext()) {
                ask(c, input.next());
            }
            c.send("quit");                  // polite goodbye; closing would also do
        }
    }

    /** A new connection (with a new client port) for every request. */
    static void runPerRequest(Iterator<String> input) throws IOException {
        while (input.hasNext()) {
            String radius = input.next();
            Connection c = connect();
            try (Socket s = c.socket()) {
                ask(c, radius);
            }
        }
    }

    static void fail(String message) {
        System.err.println(message);
        System.exit(1);
    }

    static void parseArgs(String[] args) {
        try {
            for (int i = 0; i < args.length; i++) {
                switch (args[i]) {
                    case "--host" -> host = args[++i];
                    case "--port" -> port = Integer.parseInt(args[++i]);
                    case "--mode" -> mode = args[++i];
                    case "--timeout" -> timeout = Double.parseDouble(args[++i]);
                    case "--radius" -> {
                        while (i + 1 < args.length && !args[i + 1].startsWith("--")) {
                            radii.add(args[++i]);
                        }
                    }
                    default -> throw new IllegalArgumentException("unknown option: " + args[i]);
                }
            }
            if (!mode.equals("session") && !mode.equals("per-request")) {
                throw new IllegalArgumentException("--mode must be session or per-request");
            }
        } catch (RuntimeException e) {
            System.err.println(e.getMessage() == null ? "bad arguments" : e.getMessage());
            System.err.println("usage: java AreaClient [--host H] [--port P] [--mode session|per-request] "
                    + "[--radius R ...] [--timeout S]");
            System.exit(2);
        }
    }

    public static void main(String[] args) {
        parseArgs(args);
        Iterator<String> input = radii.isEmpty() ? typedRadii() : radii.iterator();
        String where = host + " port " + port;
        try {
            if (mode.equals("session")) {
                runSession(input);
            } else {
                runPerRequest(input);
            }
        } catch (ConnectException e) {
            fail("No server is listening on " + where + ". Is it running? Right --host and --port?");
        } catch (UnknownHostException e) {
            fail("Unknown host name '" + host + "'.");
        } catch (SocketTimeoutException e) {
            fail("No answer from " + where + " within " + (timeout == Math.rint(timeout) ? String.valueOf((long) timeout) : String.valueOf(timeout))
                    + " s (wrong address, a firewall, or a busy server).");
        } catch (IOException e) {
            fail("Network error talking to " + where + ": " + e.getMessage());
        }
    }
}
