// Area server in Java: the same program as area_server.py, with the same options
// and the same protocol, so Python and Java clients and servers can be mixed.
//
//     java -cp java/out AreaServer                          all networks, port 8000, a thread per client
//     java -cp java/out AreaServer --host 127.0.0.1         this computer only
//     java -cp java/out AreaServer --mode single            one client at a time
//     java -cp java/out AreaServer --mode limited --max-clients 3
//     java -cp java/out AreaServer --delay 3                every answer takes 3 seconds
//     java -cp java/out AreaServer --ipv6                   IPv6 (and IPv4) clients
//
// Protocol: one line of UTF-8 text each way, ending in "\n".
//     client -> server   a radius        2.5
//     server -> client   the area        19.634954084936208
//                        or an error     ERROR radius must be a number
// Many radii may share one connection; "quit" or closing ends it; blank lines are ignored.

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.OutputStream;
import java.net.DatagramSocket;
import java.net.InetAddress;
import java.net.InetSocketAddress;
import java.net.ServerSocket;
import java.net.Socket;
import java.net.SocketTimeoutException;
import java.nio.charset.StandardCharsets;
import java.time.LocalTime;
import java.time.format.DateTimeFormatter;
import java.util.concurrent.Semaphore;
import java.util.regex.Pattern;

public class AreaServer {
    static final DateTimeFormatter CLOCK = DateTimeFormatter.ofPattern("HH:mm:ss");
    // A plain decimal number such as 2, 2.5, .5, -3 or 1e3. Python's float() accepts
    // the same forms, so both servers give the same answer to the same request.
    static final Pattern NUMBER = Pattern.compile("[+-]?(\\d+\\.?\\d*|\\.\\d+)([eE][+-]?\\d+)?");

    // Options (the defaults match area_server.py)
    static String host = null;
    static int port = 8000;
    static String mode = "thread";
    static int maxClients = 10;
    static double delay = 0;
    static double idleTimeout = 300;
    static boolean ipv6 = false;

    /** Print with the time and the name of the thread that is printing. */
    static synchronized void log(String message) {
        System.out.println(LocalTime.now().format(CLOCK) + " [" + Thread.currentThread().getName()
                + "] " + message);
        System.out.flush();
    }

    /** Turn one request line into one reply line. No networking in here. */
    static String computeReply(String request) {
        double radius;
        if (NUMBER.matcher(request).matches()) {
            radius = Double.parseDouble(request);
        } else {
            String word = request.toLowerCase().replaceFirst("^[+-]", "");
            if (word.equals("nan") || word.equals("inf") || word.equals("infinity")) {
                return "ERROR radius must be a finite number >= 0";
            }
            return "ERROR radius must be a number";
        }
        if (Double.isInfinite(radius) || radius < 0) {     // 1e999 is infinite; -2 is negative
            return "ERROR radius must be a finite number >= 0";
        }
        return Double.toString(Math.PI * radius * radius);
    }

    /** Talk to ONE client until it leaves. Runs in its own thread (except in --mode single). */
    static void handleClient(Socket conn) {
        String who = conn.getInetAddress().getHostAddress() + ":" + conn.getPort();
        log("connected " + who + "   (threads running: " + Thread.activeCount() + ")");
        int served = 0;
        // try-with-resources closes the socket however we leave the block
        try (conn) {
            conn.setSoTimeout((int) (idleTimeout * 1000));   // do not wait forever
            BufferedReader in = new BufferedReader(
                    new InputStreamReader(conn.getInputStream(), StandardCharsets.UTF_8));
            OutputStream out = conn.getOutputStream();
            while (true) {
                String line = in.readLine();
                if (line == null) {                      // null means the client closed the connection
                    break;
                }
                String request = line.trim();
                if (request.isEmpty()) {
                    continue;                            // ignore blank lines
                }
                if (request.equalsIgnoreCase("quit")) {
                    break;
                }
                if (delay > 0) {
                    Thread.sleep((long) (delay * 1000)); // simulate slow work
                }
                String reply = computeReply(request);
                out.write((reply + "\n").getBytes(StandardCharsets.UTF_8));
                out.flush();
                served++;
                log(who + " sent '" + request + "' -> " + reply);
            }
        } catch (SocketTimeoutException e) {
            log(who + " was silent for " + fmt(idleTimeout) + " s; disconnecting");
        } catch (IOException e) {                        // e.g. the client crashed: connection reset
            log(who + " connection error: " + e.getMessage());
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
        log("disconnected " + who + " after " + served + " request(s)");
    }

    /** Best guess at this computer's LAN address (connecting a UDP socket sends nothing). */
    static String lanAddress() {
        try (DatagramSocket probe = new DatagramSocket()) {
            probe.connect(InetAddress.getByName("10.255.255.255"), 1);
            String ip = probe.getLocalAddress().getHostAddress();
            return ip.equals("0.0.0.0") ? null : ip;
        } catch (IOException e) {
            return null;
        }
    }

    static String fmt(double seconds) {
        return seconds == Math.rint(seconds) ? String.valueOf((long) seconds) : String.valueOf(seconds);
    }

    static void printHowToConnect() {
        log("Area server listening on " + host + " port " + port + " (mode: " + mode + ")");
        boolean everywhere = host.equals("0.0.0.0") || host.equals("::");
        String local = everywhere ? "127.0.0.1" : host;
        log("  from this computer : java -cp java/out AreaClient --host " + local + " --port " + port);
        if (everywhere) {
            String ip = lanAddress();
            if (ip != null) {
                log("  from other computers: java -cp java/out AreaClient --host " + ip + " --port " + port);
            }
        } else if (host.equals("127.0.0.1") || host.equals("::1") || host.equals("localhost")) {
            log("  (other computers cannot connect: the server listens on this computer only)");
        }
        log("Press Ctrl+C to stop.");
    }

    static void usage(String problem) {
        System.err.println(problem);
        System.err.println("usage: java AreaServer [--host H] [--port P] [--mode single|thread|limited] "
                + "[--max-clients N] [--delay S] [--idle-timeout S] [--ipv6]");
        System.exit(2);
    }

    static void parseArgs(String[] args) {
        try {
            for (int i = 0; i < args.length; i++) {
                switch (args[i]) {
                    case "--host" -> host = args[++i];
                    case "--port" -> port = Integer.parseInt(args[++i]);
                    case "--mode" -> mode = args[++i];
                    case "--max-clients" -> maxClients = Integer.parseInt(args[++i]);
                    case "--delay" -> delay = Double.parseDouble(args[++i]);
                    case "--idle-timeout" -> idleTimeout = Double.parseDouble(args[++i]);
                    case "--ipv6" -> ipv6 = true;
                    default -> usage("unknown option: " + args[i]);
                }
            }
        } catch (ArrayIndexOutOfBoundsException | NumberFormatException e) {
            usage("bad or missing value: " + e.getMessage());
        }
        if (!mode.equals("single") && !mode.equals("thread") && !mode.equals("limited")) {
            usage("--mode must be single, thread or limited");
        }
        if (host == null) {
            host = ipv6 ? "::" : "0.0.0.0";   // in Java, "::" accepts IPv6 and IPv4 clients
        }
    }

    public static void main(String[] args) throws InterruptedException {
        parseArgs(args);
        ServerSocket listener;
        try {
            // socket() + bind() + listen() in three Java calls
            listener = new ServerSocket();
            listener.bind(new InetSocketAddress(InetAddress.getByName(host), port));
        } catch (IOException e) {
            System.err.println("Cannot listen on " + host + " port " + port + ": " + e.getMessage());
            System.err.println("Is another server already using that port? Try --port 9000.");
            System.exit(1);
            return;
        }
        printHowToConnect();
        Semaphore slots = new Semaphore(maxClients);     // used by --mode limited
        int clientNumber = 0;

        while (true) {
            if (mode.equals("limited")) {
                // Wait for a free slot BEFORE accepting. Meanwhile new clients
                // wait in the operating system's queue (the listen backlog).
                slots.acquire();
            }
            Socket conn;
            try {
                conn = listener.accept();
            } catch (IOException e) {
                log("accept failed: " + e.getMessage());
                if (mode.equals("limited")) {
                    slots.release();
                }
                continue;
            }
            clientNumber++;
            String name = "client-" + clientNumber;

            if (mode.equals("single")) {
                handleClient(conn);                      // nobody else is served meanwhile
            } else if (mode.equals("thread")) {
                Thread t = new Thread(() -> handleClient(conn), name);
                t.setDaemon(true);                       // Ctrl+C stops the whole server
                t.start();
            } else {
                Thread t = new Thread(() -> {
                    try {
                        handleClient(conn);
                    } finally {
                        slots.release();                 // give the slot back, even after an error
                    }
                }, name);
                t.setDaemon(true);
                t.start();
            }
        }
    }
}
