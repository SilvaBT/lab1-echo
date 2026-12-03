import socket
import time
import statistics

HOST = "127.0.0.1"
PORT = 9009

PAYLOAD_SIZES = [64, 128, 256, 512]
ROUNDS = 20

def recv_exact(sock, size):
    data = bytearray()

    while len(data) < size:
        chunk = sock.recv(size - len(data))

        if not chunk:
            raise ConnectionError("Server closed the connection.")

        data.extend(chunk)

    return bytes(data)

def main():
    print("Payload Size | Mean RTT (ms)")
    print("-" * 30)

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((HOST, PORT))

        for size in PAYLOAD_SIZES:
            payload = b"x" * size
            rtts = []

            for _ in range(ROUNDS):
                start = time.perf_counter()

                client.sendall(payload)
                response = recv_exact(client, size)

                end = time.perf_counter()

                if response != payload:
                    raise ValueError("Echo mismatch!")

                rtts.append((end - start) * 1000)

            mean_rtt = statistics.mean(rtts)

            print(f"{size:>12} | {mean_rtt:.3f}")

if __name__ == "__main__":
    main()