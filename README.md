# Lab 1 — Socket Echo Server & Latency Meter

## Student Information

* **Name:** Silvanus Oluwatobi Ilupeju
* **Matric Number:** U24CP2013
* **N:** 2013

## Project Description

This project implements a TCP and UDP echo server using Python sockets. It measures network round-trip time (RTT), investigates the effect of payload size on latency, and demonstrates concurrent client handling using Python threading.

## Personalised Parameters

| Parameter | Formula | Value |
| :--- | :--- | :--- |
| N | Given | 2013 |
| UDP rounds (R) | 5 + (N mod 16) | 18 |
| Payload sizes | 2⁶ to 2⁹ bytes | 64, 128, 256, 512 bytes |
| Concurrency cap (C) | 2 + (N mod 7) | 6 |

## Technologies Used

* Python 3.11+
* Socket Programming
* TCP
* UDP
* Threading
* Git and GitHub

## Project Structure

* `server.py` — TCP echo server.
* `client.py` — TCP client and RTT measurement.
* `server_udp.py` — UDP echo server.
* `client_udp.py` — UDP client with 18 rounds.
* `payload_sweep.py` — Measures RTT across different payload sizes.
* `server_threaded.py` — Concurrent TCP server with a six-client cap.

## Setup

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate

Running the Project
Start the TCP server:
python server.py

Run the TCP client in another terminal:
python client.py

Start the UDP server:
python server_udp.py

Run the UDP client:
python client_udp.py

Run the payload sweep:
python payload_sweep.py

Run the threaded server:
python server_threaded.py

TCP RTT Results
Record your actual measurements:
 * Minimum RTT: ___ ms
 * Mean RTT: ___ ms
 * Maximum RTT: ___ ms
The mean RTT is not zero because communication involves operating system processing, TCP handling, scheduling, and measurement overhead, even when both applications run on the same computer.

Payload Sweep Results
| Payload Size | Mean RTT |
|---|---|
| 64 bytes | ___ ms |
| 128 bytes | ___ ms |
| 256 bytes | ___ ms |
| 512 bytes | ___ ms |

Concurrency Demonstration
The threaded server supports a maximum of six simultaneous connections. When the sixth connection is active, additional connections are rejected with the message:
rejected: cap reached (6)

## Screenshots

The following screenshots provide evidence of the successful execution of the lab exercises.

### 1. TCP Echo Client
![TCP RTT Output](screenshots/01-tcp-rtt.png)

### 2. UDP Echo Client
![UDP RTT Output](screenshots/02-udp-rtt.png)

### 3. Payload Size Sweep
![Payload Sweep Results](screenshots/03-payload-sweep.png)

### 4. Concurrent Client Handling
![Concurrency Cap Results](screenshots/04-concurrency-cap.png)

Conclusion
This project demonstrates practical socket programming using TCP and UDP, RTT measurement, payload-size analysis, and concurrent client handling using Python threading.
