#!/bin/bash
# Quick test script - Press RESET on ESP32 then run this

echo "=============================================="
echo "QUICK ESP32 TEST"
echo "=============================================="
echo ""
echo "1. Press the RESET button on your ESP32 NOW"
echo "2. Wait 2 seconds..."
sleep 2
echo ""
echo "3. Reading serial port for 5 seconds..."
echo ""

python3 << 'EOF'
import serial
import time

try:
    ser = serial.Serial('/dev/cu.usbserial-10', 115200, timeout=1, dsrdtr=False, rtscts=False)
    time.sleep(2)
    ser.reset_input_buffer()

    start = time.time()
    count = 0
    while (time.time() - start) < 5:
        if ser.in_waiting:
            line = ser.readline().decode('utf-8', errors='ignore').strip()
            if line:
                print(f"  Received: {line}")
                count += 1

    print(f"\n✓ Total lines received: {count}")

    if count == 0:
        print("\n❌ PROBLEM: ESP32 not sending data")
        print("   → You need to upload the firmware first!")
    else:
        print("\n✅ SUCCESS: ESP32 is working!")

    ser.close()

except Exception as e:
    print(f"Error: {e}")
EOF
