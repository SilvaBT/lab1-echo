import socket
import time
import statistics

HOST = "127.0.0.1"
PORT = 9009
ROUNDS = 10

def main() -> None:
    rtts = []
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        for i in range(ROUNDS):
            msg = f"ping-{i}".encode()
            t0 = time.perf_counter()
            s.sendall(msg)
            reply = s.recv(len(msg))
            t1 = time.perf_counter()
            assert reply == msg, "echo mismatch"
            rtts.append((t1 - t0) * 1000.0)
        print(f"rounds={ROUNDS}")
        print(f"min={min(rtts):.3f} ms")
        print(f"mean={statistics.mean(rtts):.3f} ms")
        print(f"max={max(rtts):.3f} ms")

if __name__ == "__main__":
    main()