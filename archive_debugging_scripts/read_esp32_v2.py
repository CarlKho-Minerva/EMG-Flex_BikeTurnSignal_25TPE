#!/usr/bin/env python3
"""
ULTIMATE ESP32 Data Reader v2
==============================
This version handles ESP32 boot messages and prevents resets.
"""

import serial
import time
import sys

PORT = "/dev/cu.usbserial-10"
BAUD_RATE = 115200

print("=" * 70)
print("ESP32 RAW DATA READER v2")
print("=" * 70)
print(f"\nPort: {PORT}")
print(f"Baud Rate: {BAUD_RATE}\n")

# First, let's check if anything is being sent at all
print("Step 1: Opening port without DTR (prevents reset)...")
try:
    ser = serial.Serial(
        PORT,
        BAUD_RATE,
        timeout=0.1,
        dsrdtr=False,
        rtscts=False,
        xonxoff=False
    )

    # Explicitly prevent DTR from triggering
    ser.dtr = False
    ser.rts = False

    print("✓ Port opened")
    print("\nStep 2: Waiting for ESP32 to boot (5 seconds)...")
    time.sleep(5)

    print("\nStep 3: Reading ANY data (including boot messages)...\n")
    print("-" * 70)

    start_time = time.time()
    byte_count = 0
    line_count = 0
    numeric_count = 0

    # Read for 10 seconds
    while (time.time() - start_time) < 10:
        if ser.in_waiting > 0:
            try:
                # Read raw bytes first
                raw = ser.readline()
                byte_count += len(raw)

                # Try to decode
                line = raw.decode('utf-8', errors='replace').strip()

                if line:
                    line_count += 1
                    elapsed = time.time() - start_time

                    # Check if it's numeric (ADC value)
                    if line.isdigit():
                        value = int(line)
                        numeric_count += 1
                        print(f"[{elapsed:6.2f}s] ADC: {value:4d}")
                    else:
                        # Print everything else (boot messages, status, etc.)
                        print(f"[{elapsed:6.2f}s] MSG: {line[:70]}")

            except Exception as e:
                print(f"Error reading: {e}")

        time.sleep(0.001)

    print("-" * 70)
    print(f"\n📊 RESULTS:")
    print(f"   Bytes received:    {byte_count}")
    print(f"   Lines received:    {line_count}")
    print(f"   Numeric values:    {numeric_count}")

    if byte_count == 0:
        print("\n❌ NO DATA AT ALL!")
        print("\n🔧 This means:")
        print("   1. ESP32 is not running the firmware")
        print("   2. OR the serial cable doesn't support data")
        print("   3. OR the ESP32 is in a bad state")
        print("\n💡 TRY THIS:")
        print("   1. Press the RESET button on your ESP32 NOW")
        print("   2. Then run this script again immediately")
        print("   3. OR try: ~/.platformio/penv/bin/platformio device monitor")

    elif numeric_count == 0:
        print("\n⚠️  Data received but no ADC values!")
        print("   The ESP32 is sending something, but not sensor readings.")
        print("   It might be stuck in boot mode or showing error messages.")

    else:
        print(f"\n✅ SUCCESS! Receiving {numeric_count} ADC values!")
        rate = numeric_count / 10.0
        print(f"   Sampling rate: ~{rate:.1f} Hz")

    ser.close()

except serial.SerialException as e:
    print(f"❌ ERROR: {e}")
    sys.exit(1)
except KeyboardInterrupt:
    print("\n\nStopped by user")
    ser.close()
except Exception as e:
    print(f"❌ UNEXPECTED ERROR: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("\n" + "=" * 70)
