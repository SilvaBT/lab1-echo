import socket

HOST = "127.0.0.1"
PORT = 9009

def main():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as server:
            server.bind((HOST, PORT))

            print(f"UDP Echo Server listening on {HOST}:{PORT}")

            while True:
                data, address = server.recvfrom(65535)

                print(f"Received datagram from {address}")

                server.sendto(data, address)

    except KeyboardInterrupt:
        print("\nUDP Server shutting down.")

if __name__ == "__main__":
    main()