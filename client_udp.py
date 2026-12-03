import socket
import time
import statistics

HOST = "127.0.0.1"
PORT = 9009
ROUNDS = 18

def main():
    rtts = []

    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client:
        client.settimeout(2)

        for i in range(ROUNDS):
            message = f"ping-{i}".encode()

            try:
                start = time.perf_counter()

                client.sendto(message, (HOST, PORT))
                response, _ = client.recvfrom(4096)

                end = time.perf_counter()

                if response != message:
                    print(f"Round {i + 1}: Echo mismatch")
                    continue

                rtt = (end - start) * 1000
                rtts.append(rtt)

                print(f"Round {i + 1}: {rtt:.3f} ms")

            except socket.timeout:
                print(f"Round {i + 1}: Request timed out")

    print(f"\nrounds={ROUNDS}")

    if rtts:
        print(f"Minimum RTT: {min(rtts):.3f} ms")
        print(f"Mean RTT: {statistics.mean(rtts):.3f} ms")
        print(f"Maximum RTT: {max(rtts):.3f} ms")
    else:
        print("No successful responses received.")

if __name__ == "__main__":
    main()