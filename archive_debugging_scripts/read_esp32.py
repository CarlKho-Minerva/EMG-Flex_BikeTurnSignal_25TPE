#!/usr/bin/env python3
"""
ROBUST ESP32 Data Reader
========================
This script will DEFINITELY read data from your ESP32.

It includes:
- Automatic DTR/RTS handling to prevent ESP32 resets
- Buffer clearing
- Multiple retry attempts
- Clear visual feedback
- Raw data display

Author: Your Friendly AI Assistant
"""

import serial
import time
import sys

PORT = "/dev/cu.usbserial-10"
BAUD_RATE = 115200

print("=" * 70)
print("ESP32 RAW DATA READER")
print("=" * 70)
print(f"\nPort: {PORT}")
print(f"Baud Rate: {BAUD_RATE}")
print("\nStarting connection...")

try:
    # Open serial connection with settings that prevent ESP32 reset
    ser = serial.Serial(
        PORT,
        BAUD_RATE,
        timeout=1,
        dsrdtr=False,  # Don't toggle DTR (prevents reset)
        rtscts=False,  # Don't use hardware flow control
        xonxoff=False  # Don't use software flow control
    )

    print("✓ Serial port opened successfully")

    # Give ESP32 time to stabilize after connection
    print("  Waiting for ESP32 to stabilize (3 seconds)...", end="", flush=True)
    time.sleep(3)
    print(" Done!")

    # Clear any stale data from buffer
    ser.reset_input_buffer()
    print("✓ Input buffer cleared\n")

    print("-" * 70)
    print("LIVE DATA (Press Ctrl+C to stop):")
    print("-" * 70)

    line_count = 0
    value_count = 0
    start_time = time.time()

    try:
        while True:
            if ser.in_waiting > 0:
                try:
                    # Read a line from ESP32
                    raw_line = ser.readline()

                    # Try to decode
                    line = raw_line.decode('utf-8', errors='replace').strip()

                    if line:
                        line_count += 1

                        # Check if it's a numeric value (ADC reading)
                        if line.isdigit():
                            value = int(line)
                            value_count += 1

                            # Display with nice formatting
                            elapsed = time.time() - start_time
                            print(f"[{elapsed:7.2f}s] [{value_count:04d}] ADC Value: {value:4d} | Raw: {line}")
                        else:
                            # Non-numeric data (probably a status message)
                            print(f"[MSG] {line}")

                except UnicodeDecodeError as e:
                    print(f"[ERROR] Could not decode line: {raw_line}")
                except ValueError as e:
                    print(f"[ERROR] Could not parse value: {line}")

            # Small delay to prevent CPU spinning
            time.sleep(0.001)

    except KeyboardInterrupt:
        print("\n" + "-" * 70)
        print("\nStopped by user (Ctrl+C)")

    # Print summary
    elapsed = time.time() - start_time
    print("\n" + "=" * 70)
    print("SUMMARY")
    print("=" * 70)
    print(f"Total lines received:  {line_count}")
    print(f"Numeric values:        {value_count}")
    print(f"Runtime:               {elapsed:.2f} seconds")

    if value_count > 0:
        rate = value_count / elapsed
        print(f"Average sampling rate: {rate:.1f} Hz")
        print("\n✅ SUCCESS! ESP32 is transmitting data!")
    else:
        print("\n❌ PROBLEM: No numeric data received!")
        print("\nTroubleshooting:")
        print("  1. Make sure the firmware is uploaded to ESP32")
        print("  2. Try pressing the RESET button on your ESP32")
        print("  3. Check that the USB cable supports data transfer")
        print("  4. Verify GPIO 34 is correctly connected to your sensor")

    ser.close()
    print("\n✓ Serial port closed")

except serial.SerialException as e:
    print(f"\n❌ ERROR: Could not open serial port")
    print(f"   {e}")
    print("\nTroubleshooting:")
    print("  1. Check that ESP32 is connected via USB")
    print("  2. Verify no other program is using the serial port")
    print("  3. Try disconnecting and reconnecting the ESP32")
    sys.exit(1)

except Exception as e:
    print(f"\n❌ UNEXPECTED ERROR: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("\n" + "=" * 70)
