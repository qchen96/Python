"""Lab 1.6, part C: a tiny web server built from a plain socket.

Run it, then open http://127.0.0.1:8080/ in a web browser.
Press Ctrl+C to stop it.
"""
import html
import os
import socket
import threading

HOST = "127.0.0.1"
PORT = 8080


def handle_browser(connection, client_address):
    """Runs in its own thread: read one HTTP request, send one HTTP response."""
    reader = connection.makefile("r", encoding="iso-8859-1", newline="\r\n")
    try:
        request_line = reader.readline().rstrip("\r\n")   # for example: GET / HTTP/1.1
        if not request_line:
            return                       # the browser opened a connection but sent nothing
        print(f"\nRequest from {client_address}: {request_line}")
        while True:                      # the headers end with an empty line
            header = reader.readline().rstrip("\r\n")
            if not header:
                break
            print(f"    {header}")

        method, path, version = request_line.split(" ", 2)
        body = (
            "<html><body>"
            "<h1>Hello from my socket web server!</h1>"
            f"<p>You asked for the path <b>{html.escape(path)}</b> "
            f"using the method <b>{html.escape(method)}</b>.</p>"
            "</body></html>"
        ).encode("utf-8")
        status_line = "HTTP/1.1 200 OK" if path == "/" else "HTTP/1.1 404 Not Found"
        headers = (
            f"{status_line}\r\n"
            "Content-Type: text/html; charset=utf-8\r\n"
            f"Content-Length: {len(body)}\r\n"
            "Connection: close\r\n"
            "\r\n"
        ).encode("ascii")
        connection.sendall(headers + body)
        print(f"Sent: {status_line} ({len(body)} bytes of HTML)")
    except (OSError, ValueError):
        pass                             # broken or unusual request: just drop it
    finally:
        reader.close()
        connection.close()


def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    if os.name != "nt":   # macOS and Linux only: allow restarting the server right away
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((HOST, PORT))
    server_socket.listen()
    server_socket.settimeout(1.0)        # lets Ctrl+C work on Windows
    print(f"Web server running. Open http://{HOST}:{PORT}/ in your browser (Ctrl+C to stop)")
    try:
        while True:
            try:
                connection, client_address = server_socket.accept()
            except socket.timeout:
                continue
            threading.Thread(target=handle_browser,
                             args=(connection, client_address), daemon=True).start()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server_socket.close()


if __name__ == "__main__":
    main()
