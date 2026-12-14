// Step 1: the smallest useful TCP client, in Java.
// Start a step 1 server first (Java or Python), then run:
//
//     java -cp java/out Step1Client

import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.io.OutputStream;
import java.net.Socket;
import java.nio.charset.StandardCharsets;
import java.util.Scanner;

public class Step1Client {
    static final String HOST = "127.0.0.1";  // where the server runs
    static final int PORT = 8000;            // the port the server is listening on

    public static void main(String[] args) throws Exception {
        System.out.print("Radius: ");
        String radius = new Scanner(System.in).nextLine();

        // 1-2. socket() + connect(): the Socket constructor does both
        Socket client = new Socket(HOST, PORT);

        // 3. send a line, read a line
        OutputStream out = client.getOutputStream();
        out.write((radius + "\n").getBytes(StandardCharsets.UTF_8));
        BufferedReader in = new BufferedReader(
                new InputStreamReader(client.getInputStream(), StandardCharsets.UTF_8));
        System.out.println("Area from server: " + in.readLine());

        // 4. close(): hang up
        client.close();
    }
}
