#!/usr/bin/python3
import time
import subprocess

switch = "s1"
interval = 2  # seconds

prev_rx = 0
prev_tx = 0

while True:
    output = subprocess.getoutput(f"sudo ovs-ofctl dump-ports {switch}")
    for line in output.split('\n'):
        if "rx bytes" in line:
            parts = line.split(',')
            rx_bytes = int(parts[1].split('=')[1])
            tx_bytes = int(parts[3].split('=')[1])
            if prev_rx != 0:
                rx_rate = (rx_bytes - prev_rx) / interval
                tx_rate = (tx_bytes - prev_tx) / interval
                print(f"RX: {rx_rate} B/s, TX: {tx_rate} B/s")
            prev_rx = rx_bytes
            prev_tx = tx_bytes
    time.sleep(interval)
