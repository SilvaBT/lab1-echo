import socket

HOST = "127.0.0.1"
PORT = 9009

def main() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as srv:
        srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        srv.bind((HOST, PORT))
        srv.listen()
        print(f"Echo server listening on {HOST}:{PORT}")
        while True:
            conn, addr = srv.accept()
            with conn:
                print(f"Connection from {addr}")
                while True:
                    data = conn.recv(4096)
                    if not data:
                        break
                    conn.sendall(data)

if __name__ == "__main__":
    main()