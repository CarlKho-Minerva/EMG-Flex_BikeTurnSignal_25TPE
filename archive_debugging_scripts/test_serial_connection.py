#!/usr/bin/env python3
"""
Quick ESP32 Serial Connection Diagnostic
=========================================
This script helps debug serial communication issues with the ESP32.
"""

import serial
import time
import sys

PORT = "/dev/cu.usbserial-10"
BAUD_RATES = [9600, 57600, 115200]  # Common baud rates to test

print("=" * 70)
print("ESP32 SERIAL DIAGNOSTIC TOOL")
print("=" * 70)

for baud in BAUD_RATES:
    print(f"\n\nTesting {PORT} at {baud} baud...")
    print("-" * 70)

    try:
        # Try with different DTR/RTS settings to prevent reset
        ser = serial.Serial(
            PORT,
            baud,
            timeout=1,
            dsrdtr=False,  # Don't use DTR/DSR
            rtscts=False   # Don't use RTS/CTS
        )

        print(f"✓ Port opened successfully")
        print(f"  Waiting for ESP32 to stabilize...", end="", flush=True)
        time.sleep(3)  # Give ESP32 time to boot
        print(" Done!")

        # Clear buffer
        ser.reset_input_buffer()
        print(f"✓ Buffer cleared")

        # Try to read data for 5 seconds
        print(f"\n📡 Reading data for 5 seconds...")
        print(f"   (Press Ctrl+C to skip to next baud rate)\n")

        start_time = time.time()
        line_count = 0

        try:
            while (time.time() - start_time) < 5:
                if ser.in_waiting:
                    try:
                        line = ser.readline().decode('utf-8', errors='ignore').strip()
                        if line:
                            print(f"   [{line_count:03d}] {line[:100]}")  # Limit line length
                            line_count += 1
                    except Exception as e:
                        print(f"   ⚠ Decode error: {e}")

                time.sleep(0.01)  # Small delay

        except KeyboardInterrupt:
            print("\n   Skipping to next baud rate...")

        print(f"\n📊 Results: {line_count} lines received in 5 seconds")

        if line_count > 0:
            print(f"\n✓✓✓ SUCCESS! ESP32 is working at {baud} baud! ✓✓✓")
            print(f"    If this baud rate differs from your script, update it.")
            ser.close()
            break
        else:
            print(f"✗ No data received at {baud} baud")

        ser.close()

    except serial.SerialException as e:
        print(f"✗ Failed to open port: {e}")
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        import traceback
        traceback.print_exc()

print("\n" + "=" * 70)
print("DIAGNOSTIC COMPLETE")
print("=" * 70)

print("\n🔧 TROUBLESHOOTING TIPS:")
print("  1. If no baud rate worked:")
print("     → Check that ESP32 firmware is uploaded (use PlatformIO)")
print("     → Verify the firmware is running (press RST button on ESP32)")
print("     → Try a different USB cable (some are power-only)")
print("  ")
print("  2. If you see garbage characters:")
print("     → Wrong baud rate - use the one that showed readable numbers")
print("  ")
print("  3. If ESP32 keeps resetting:")
print("     → Check power supply (USB port may be insufficient)")
print("     → Try adding 'dtr=False' to Serial() call")
print("  ")
print("  4. Check ESP32 is actually running:")
print("     → Look for LED blinking or use serial monitor in PlatformIO")
