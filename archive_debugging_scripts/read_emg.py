#!/usr/bin/env python3
"""
ESP32 Data Reader - WORKING VERSION
====================================
This script reads raw ADC values from your ESP32.

The ESP32 starts transmitting immediately after boot/reset.
This script will:
1. Reset the ESP32
2. Capture all output including boot messages
3. Filter and display only the numeric ADC values

Press Ctrl+C to stop.
"""

import serial
import time
import sys

PORT = "/dev/cu.usbserial-10"
BAUD_RATE = 115200

def main():
    print("=" * 70)
    print("ESP32 EMG DATA READER - WORKING!")
    print("=" * 70)
    print(f"\nConnecting to {PORT} at {BAUD_RATE} baud...")

    try:
        # Open serial connection
        ser = serial.Serial(PORT, BAUD_RATE, timeout=0.1)
        print("✓ Connected!")

        # Reset the ESP32 to start fresh
        print("\nResetting ESP32...")
        ser.dtr = True
        time.sleep(0.1)
        ser.dtr = False

        print("Waiting for ESP32 to boot...")
        time.sleep(2)

        print("\n" + "=" * 70)
        print("LIVE ADC DATA (Press Ctrl+C to stop)")
        print("=" * 70 + "\n")

        count = 0
        start_time = time.time()
        values = []

        try:
            while True:
                if ser.in_waiting > 0:
                    try:
                        line = ser.readline().decode('utf-8', errors='ignore').strip()

                        # Only process numeric values (ADC readings)
                        if line.isdigit():
                            value = int(line)

                            # Validate it's a reasonable 12-bit ADC value (0-4095)
                            if 0 <= value <= 4095:
                                count += 1
                                values.append(value)

                                # Display every 10th value to avoid spam
                                if count % 10 == 0:
                                    elapsed = time.time() - start_time
                                    avg = sum(values[-100:]) / min(len(values), 100)
                                    print(f"[{count:05d}] Value: {value:4d} | Avg(last 100): {avg:7.2f} | Time: {elapsed:6.2f}s")

                    except (UnicodeDecodeError, ValueError):
                        # Skip lines that can't be decoded or parsed
                        pass

                time.sleep(0.001)

        except KeyboardInterrupt:
            print("\n" + "=" * 70)
            print("STOPPED")
            print("=" * 70)

            elapsed = time.time() - start_time

            print(f"\n📊 Statistics:")
            print(f"   Total values:      {count}")
            print(f"   Runtime:           {elapsed:.2f} seconds")

            if count > 0:
                rate = count / elapsed
                avg_value = sum(values) / len(values)
                min_value = min(values)
                max_value = max(values)

                print(f"   Sampling rate:     {rate:.1f} Hz")
                print(f"   Average value:     {avg_value:.2f}")
                print(f"   Min value:         {min_value}")
                print(f"   Max value:         {max_value}")
                print(f"   Range:             {max_value - min_value}")

                print("\n✅ ESP32 is working perfectly!")
            else:
                print("\n❌ No data received")

        ser.close()
        print("\n✓ Serial port closed\n")

    except serial.SerialException as e:
        print(f"\n❌ Serial Error: {e}")
        print("\nTroubleshooting:")
        print("  • Ensure ESP32 is connected via USB")
        print("  • Check no other program is using the port")
        print("  • Try unplugging and reconnecting the ESP32")
        sys.exit(1)

    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
