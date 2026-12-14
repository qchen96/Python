// Step 1: the smallest useful TCP server, in Java.
// It serves ONE client, answers ONE request, and exits.
//
//     javac -d java/out java/src/*.java
//     java -cp java/out Step1Server
// then, in a second terminal:
//     java -cp java/out Step1Client      (or: python step1_client.py)
//
// Java splits the server socket into two classes: ServerSocket only waits for
// connections; each accepted connection is a Socket.

import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.io.OutputStream;
import java.net.InetAddress;
import java.net.ServerSocket;
import java.net.Socket;
import java.nio.charset.StandardCharsets;

public class Step1Server {
    static final String HOST = "127.0.0.1";  // "this computer only" (localhost)
    static final int PORT = 8000;            // any free number from 1024 to 65535

    public static void main(String[] args) throws Exception {
        // 1-3. socket() + bind() + listen(): the ServerSocket constructor does all three
        ServerSocket server = new ServerSocket(PORT, 50, InetAddress.getByName(HOST));
        System.out.println("Waiting for one client on " + HOST + ":" + PORT + " ...");

        // 4. accept(): wait for a client; returns a NEW socket for talking to it
        Socket conn = server.accept();
        System.out.println("Client connected from " + conn.getRemoteSocketAddress());

        // 5. read and write: wrap the byte streams so we can read a line of text
        BufferedReader in = new BufferedReader(
                new InputStreamReader(conn.getInputStream(), StandardCharsets.UTF_8));
        OutputStream out = conn.getOutputStream();
        double radius = Double.parseDouble(in.readLine().trim());   // String -> double
        double area = Math.PI * radius * radius;
        out.write((area + "\n").getBytes(StandardCharsets.UTF_8)); // String -> bytes
        System.out.println("radius " + radius + " -> area " + area);

        // 6. close(): hang up, and give the port back
        conn.close();
        server.close();
    }
}
