#!/usr/bin/env python3
"""
ESP32 Simple Reader - No Reset Required
========================================
Just connects and reads. No fancy reset logic.
The ESP32 should already be running and transmitting.

If you don't see data, press the RESET button on your ESP32
BEFORE running this script.
"""

import serial
import time
import sys

PORT = "/dev/cu.usbserial-10"
BAUD_RATE = 115200

print("=" * 70)
print("ESP32 SIMPLE READER")
print("=" * 70)
print("\n💡 TIP: If no data appears, press RESET on your ESP32 and")
print("        run this script again immediately.\n")
print(f"Connecting to {PORT}...")

try:
    # Open with minimal settings - don't mess with DTR/RTS
    ser = serial.Serial(
        PORT,
        BAUD_RATE,
        timeout=0.5,
        dsrdtr=False,
        rtscts=False
    )

    # Don't touch DTR/RTS
    ser.dtr = False
    ser.rts = False

    print("✓ Connected!")
    print("\nReading data (wait 3 seconds)...")
    time.sleep(3)

    print("\n" + "=" * 70)
    print("LIVE DATA")
    print("=" * 70 + "\n")

    count = 0
    start_time = time.time()

    try:
        while True:
            if ser.in_waiting > 0:
                try:
                    line = ser.readline().decode('utf-8', errors='ignore').strip()

                    if line.isdigit():
                        value = int(line)
                        if 0 <= value <= 4095:
                            count += 1
                            # Print every value initially, then every 50th
                            if count <= 20 or count % 50 == 0:
                                elapsed = time.time() - start_time
                                print(f"[{count:05d}] {value:4d}  ({elapsed:.1f}s)")
                    elif line:
                        # Print non-numeric messages (like boot messages)
                        if count == 0:  # Only show these before data starts
                            print(f"[MSG] {line[:60]}")

                except:
                    pass

            time.sleep(0.001)

    except KeyboardInterrupt:
        print("\n" + "=" * 70)
        elapsed = time.time() - start_time
        print(f"\n✓ Received {count} values in {elapsed:.1f} seconds")

        if count > 0:
            rate = count / elapsed
            print(f"✓ Sampling rate: {rate:.1f} Hz")
            print("\n🎉 SUCCESS! Your ESP32 is working!")
        else:
            print("\n❌ No data received!")
            print("\n🔧 Try this:")
            print("   1. Press the RESET button on your ESP32")
            print("   2. Run this script again immediately")
            print("   3. If still nothing, check the USB cable")

    ser.close()
    print()

except serial.SerialException as e:
    print(f"\n❌ Error: {e}")
    sys.exit(1)

except KeyboardInterrupt:
    print("\n\nStopped\n")
    sys.exit(0)
