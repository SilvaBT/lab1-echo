import socket
import threading

HOST = "127.0.0.1"
PORT = 9009
MAX_CONNECTIONS = 6

active = 0
lock = threading.Lock()

def handle_client(conn, address):
    global active

    try:
        print(f"Connected: {address}")

        with conn:
            while True:
                data = conn.recv(4096)

                if not data:
                    break

                conn.sendall(data)

    finally:
        with lock:
            active -= 1
            print(f"Disconnected: {address} | active={active}")

def main():
    global active

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
            server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            server.bind((HOST, PORT))
            server.listen()

            print(f"Threaded server listening on {HOST}:{PORT}")
            print(f"Connection cap: {MAX_CONNECTIONS}")

            while True:
                conn, address = server.accept()

                with lock:
                    if active >= MAX_CONNECTIONS:
                        print(
                            f"active={active} | "
                            f"rejected: cap reached ({MAX_CONNECTIONS})"
                        )
                        conn.close()
                        continue

                    active += 1
                    print(f"active={active}")

                thread = threading.Thread(
                    target=handle_client,
                    args=(conn, address),
                    daemon=True
                )

                thread.start()

    except KeyboardInterrupt:
        print("\nThreaded server shutting down.")

if __name__ == "__main__":
    main()