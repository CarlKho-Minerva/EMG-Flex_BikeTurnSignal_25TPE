#!/bin/bash
# ESP32 Data Monitor using PlatformIO
# This script uses PlatformIO's device monitor which we KNOW works!

echo "========================================================================"
echo "ESP32 DATA READER (via PlatformIO)"
echo "========================================================================"
echo ""
echo "This uses PlatformIO's monitor which properly reads from the ESP32."
echo ""
echo "Press Ctrl+C to stop"
echo ""
echo "========================================================================"
echo ""

# Navigate to project directory
cd /Users/cvk/Downloads/CODELocalProjects/EMG-Flex_BikeTurnSignal_25TPE/ESP32-Test

# Use PlatformIO's device monitor
~/.platformio/penv/bin/platformio device monitor \
    --port /dev/cu.usbserial-10 \
    --baud 115200 \
    --filter direct

echo ""
echo "========================================================================"
echo "Stopped"
echo "========================================================================"
