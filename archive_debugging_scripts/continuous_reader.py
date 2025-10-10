#!/usr/bin/env python3
"""
ESP32 Reader - CONTINUOUS MODE
===============================
This script reads EVERYTHING from the moment it connects,
including boot messages, and keeps reading continuously.
"""

import serial
import time
import sys

PORT = "/dev/cu.usbserial-10"
BAUD_RATE = 115200

def main():
    print("=" * 70)
    print("ESP32 CONTINUOUS READER")
    print("=" * 70)
    print(f"\nPort: {PORT} | Baud: {BAUD_RATE}")
    print("\nConnecting...")

    try:
        # Open port
        ser = serial.Serial(
            PORT,
            BAUD_RATE,
            timeout=0.1,
            dsrdtr=False,
            rtscts=False
        )

        print("✓ Connected!\n")
        print("Starting immediate read (catching everything including boot)...\n")
        print("=" * 70)
        print("LIVE OUTPUT")
        print("=" * 70 + "\n")

        count = 0
        numeric_count = 0
        start_time = time.time()

        # Start reading IMMEDIATELY
        try:
            while True:
                if ser.in_waiting > 0:
                    try:
                        raw = ser.readline()
                        line = raw.decode('utf-8', errors='replace').strip()

                        if line:
                            count += 1
                            elapsed = time.time() - start_time

                            # Check if numeric (ADC value)
                            if line.isdigit():
                                value = int(line)
                                if 0 <= value <= 4095:
                                    numeric_count += 1

                                    # Show first 20, then every 100th
                                    if numeric_count <= 20 or numeric_count % 100 == 0:
                                        print(f"[{elapsed:6.1f}s] ADC #{numeric_count:05d}: {value:4d}")
                            else:
                                # Show all non-numeric output
                                print(f"[{elapsed:6.1f}s] {line[:65]}")

                    except Exception as e:
                        pass

                # Minimal delay
                time.sleep(0.0001)

        except KeyboardInterrupt:
            print("\n" + "=" * 70)
            print("STOPPED")
            print("=" * 70)

            elapsed = time.time() - start_time

            print(f"\n📊 Summary:")
            print(f"   Total lines:       {count}")
            print(f"   Numeric values:    {numeric_count}")
            print(f"   Runtime:           {elapsed:.1f}s")

            if numeric_count > 0:
                rate = numeric_count / elapsed
                print(f"   Sampling rate:     {rate:.1f} Hz")
                print("\n🎉 SUCCESS! ESP32 is transmitting data!")
            else:
                print("\n❌ No numeric values received")
                print("\nℹ️  If you saw boot messages but no ADC values:")
                print("   • The ESP32 booted but isn't running the loop")
                print("   • Try pressing RESET on the ESP32")
                print("   • Check that firmware uploaded successfully")

        ser.close()
        print("\n✓ Port closed\n")

    except serial.SerialException as e:
        print(f"\n❌ Serial Error: {e}\n")
        sys.exit(1)

    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
