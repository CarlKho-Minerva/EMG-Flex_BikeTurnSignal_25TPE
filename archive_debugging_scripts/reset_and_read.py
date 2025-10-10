#!/usr/bin/env python3
"""
ESP32 Reset and Read
====================
This script will:
1. Reset the ESP32 via DTR
2. Immediately start reading data

This ensures we catch everything from boot.
"""

import serial
import time
import sys

PORT = "/dev/cu.usbserial-10"
BAUD_RATE = 115200

print("=" * 70)
print("ESP32 RESET AND READ")
print("=" * 70)

try:
    # Step 1: Open port and trigger reset
    print("\n1. Opening port and triggering ESP32 reset...")
    ser = serial.Serial(
        PORT,
        BAUD_RATE,
        timeout=0.1
    )

    # Toggle DTR to reset ESP32
    ser.dtr = True
    time.sleep(0.1)
    ser.dtr = False

    print("✓ Reset signal sent!")
    print("\n2. Waiting for ESP32 to boot (2 seconds)...")
    time.sleep(2)

    # Clear boot messages
    ser.reset_input_buffer()

    print("\n3. Reading live data...\n")
    print("-" * 70)

    start_time = time.time()
    count = 0

    try:
        while True:
            if ser.in_waiting > 0:
                raw = ser.readline()
                line = raw.decode('utf-8', errors='replace').strip()

                if line:
                    elapsed = time.time() - start_time

                    if line.isdigit():
                        value = int(line)
                        count += 1
                        print(f"[{elapsed:6.2f}s] [{count:04d}] {value:4d}")
                    else:
                        print(f"[{elapsed:6.2f}s] {line}")

            time.sleep(0.001)

    except KeyboardInterrupt:
        print("\n" + "-" * 70)
        print(f"\n✓ Received {count} ADC values")

        if count > 0:
            elapsed = time.time() - start_time
            rate = count / elapsed
            print(f"✓ Average rate: {rate:.1f} Hz")
            print("\n✅ ESP32 IS WORKING!")
        else:
            print("\n❌ No ADC values received")

    ser.close()

except Exception as e:
    print(f"\n❌ ERROR: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("\n" + "=" * 70)
