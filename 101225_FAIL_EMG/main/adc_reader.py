#!/usr/bin/env python3
"""
ESP32 ADC Reader - FIXED VERSION
=================================
Properly reads complete 12-bit ADC values (0-4095) from ESP32.

This version ensures we read complete lines and validate proper ADC values.
"""

import serial
import time
import sys


PORT = "/dev/cu.usbserial-10"
BAUD_RATE = 115200


def main():
    print("=" * 70)
    print("ESP32 12-BIT ADC READER (Fixed)")
    print("=" * 70)
    print(f"\nPort: {PORT} | Baud: {BAUD_RATE}")
    print("ADC Range: 0-4095 (12-bit)")
    print("\nConnecting...")

    try:
        # Open serial port
        ser = serial.Serial(
            PORT,
            BAUD_RATE,
            timeout=1,  # 1 second timeout for readline
            dsrdtr=False,
            rtscts=False
        )

        ser.dtr = False
        ser.rts = False

        print("✓ Connected!")
        print("\nStarting data collection...\n")
        print("=" * 70)
        print("LIVE 12-BIT ADC DATA")
        print("=" * 70 + "\n")

        count = 0
        valid_count = 0
        invalid_count = 0
        start_time = time.time()
        values = []

        try:
            while True:
                try:
                    # Read a complete line (waits for \n)
                    line = ser.readline().decode('utf-8', errors='ignore').strip()

                    if line:
                        count += 1

                        # Try to parse as integer
                        if line.isdigit():
                            value = int(line)

                            # Validate it's a proper 12-bit ADC value
                            if 0 <= value <= 4095:
                                valid_count += 1
                                values.append(value)

                                # Display every 50th value
                                if valid_count <= 10 or valid_count % 50 == 0:
                                    elapsed = time.time() - start_time
                                    avg = sum(values[-100:]) / min(len(values), 100)
                                    print(
                                        f"[{valid_count:05d}] "
                                        f"Value: {value:4d} | "
                                        f"Avg: {avg:7.2f} | "
                                        f"Time: {elapsed:6.2f}s"
                                    )
                            else:
                                # Value out of range
                                invalid_count += 1
                                if invalid_count <= 5:
                                    print(f"⚠️  Out of range: {value}")
                        else:
                            # Non-numeric line (boot message, etc.)
                            if valid_count == 0 and len(line) > 3:
                                print(f"[MSG] {line[:60]}")

                except UnicodeDecodeError:
                    pass
                except ValueError:
                    pass

        except KeyboardInterrupt:
            print("\n" + "=" * 70)
            print("STOPPED")
            print("=" * 70)

            elapsed = time.time() - start_time

            print(f"\n📊 Statistics:")
            print(f"   Total lines read:      {count}")
            print(f"   Valid ADC values:      {valid_count}")
            print(f"   Invalid values:        {invalid_count}")
            print(f"   Runtime:               {elapsed:.2f} seconds")

            if valid_count > 0:
                rate = valid_count / elapsed
                avg_value = sum(values) / len(values)
                min_value = min(values)
                max_value = max(values)

                print(f"\n   Sampling rate:         {rate:.1f} Hz")
                print(f"   Average value:         {avg_value:.2f}")
                print(f"   Min value:             {min_value}")
                print(f"   Max value:             {max_value}")
                print(f"   Range:                 {max_value - min_value}")

                # Voltage calculation (assuming 3.3V reference)
                avg_voltage = (avg_value / 4095.0) * 3.3
                print(f"   Average voltage:       {avg_voltage:.3f}V")

                print("\n✅ SUCCESS! ESP32 is transmitting proper 12-bit ADC data!")
            else:
                print("\n❌ No valid ADC values received")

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
