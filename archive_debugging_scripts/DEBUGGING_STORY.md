# ESP32 Serial Communication Debugging Story

**Date:** October 10, 2025
**Problem:** Python could not reliably read 12-bit ADC values from ESP32
**Status:** ✅ RESOLVED

---

## The Problem

The ESP32 was running firmware that continuously transmitted 12-bit ADC values (0-4095) over serial at 115200 baud, but Python scripts were failing to read the data correctly. When using PlatformIO's device monitor, the data appeared perfectly:

```
3518
3515
3520
3514
```

But Python scripts showed either:
- No data at all (0 values received)
- Fragmented numbers like `35`, `216.1s]`, `30`

---

## Root Causes Identified

### 1. **Timeout Too Short**
Early scripts used `timeout=0.1` (100ms) which was insufficient for `readline()` to capture complete lines ending with `\n`. This caused partial line reads.

### 2. **Reading Too Aggressively**
Using `sleep(0.0001)` (0.1ms) between reads caused the script to read mid-transmission, catching incomplete data.

### 3. **DTR/RTS Reset Issues**
Opening the serial port with default settings was triggering ESP32 resets via DTR pin, causing the device to reboot but Python missing the subsequent data transmission.

### 4. **Buffer Timing**
Not allowing sufficient time for the ESP32 to boot and start transmitting before attempting to read data.

---

## The Solution

### Final Working Configuration (`adc_reader.py`)

```python
ser = serial.Serial(
    PORT,
    BAUD_RATE,
    timeout=1,          # ✅ 1 second timeout for complete line reads
    dsrdtr=False,       # ✅ Prevent DTR reset
    rtscts=False        # ✅ No hardware flow control
)

# Explicitly prevent control signals
ser.dtr = False
ser.rts = False

# Read complete lines
line = ser.readline().decode('utf-8', errors='ignore').strip()

# Validate 12-bit range
if line.isdigit():
    value = int(line)
    if 0 <= value <= 4095:
        # Process valid ADC value
```

### Key Success Factors

1. **Proper Timeout:** `timeout=1` second ensures `readline()` waits for complete `\n`-terminated lines
2. **DTR Control:** Explicitly setting `dsrdtr=False` and `ser.dtr = False` prevents unwanted resets
3. **Complete Line Reading:** Using `readline()` instead of `read()` ensures we get complete data
4. **Validation:** Checking both `isdigit()` and range (0-4095) filters out incomplete reads

---

## Results

### Before Fix
- **Values received:** 0 or fragmented
- **Success rate:** 0%
- **Data quality:** Unusable

### After Fix
- **Values received:** 1870 in 20 seconds
- **Sampling rate:** 91.8 Hz (target: ~90 Hz)
- **Valid range:** All values within 0-4095 ✅
- **Invalid values:** 0 ✅
- **Success rate:** 100%
- **Average value:** 3511.69 (~2.83V)

---

## Files Created During Debug Process

### Archived Scripts (in `archive_debugging_scripts/`)
- `test_serial_connection.py` - Baud rate tester
- `read_esp32.py` - Initial attempt with reset prevention
- `read_esp32_v2.py` - Boot message handler
- `reset_and_read.py` - DTR reset trigger version
- `read_emg.py` - Working version with reset
- `simple_reader.py` - No-reset simple version
- `continuous_reader.py` - Aggressive continuous reader (fragmented output)
- `quick_test.sh` - Bash test script
- `monitor.sh` - PlatformIO monitor wrapper

### Production Files (kept)
- `adc_reader.py` - ✅ **THE WORKING SOLUTION**
- `src/main.cpp` - ESP32 firmware
- `data_collector.py` - Updated data collection script

---

## Lessons Learned

1. **PySerial timeout matters:** Too short causes incomplete reads, too long wastes time
2. **ESP32 resets on DTR:** Must explicitly disable if you don't want reboot behavior
3. **readline() needs proper termination:** The ESP32 firmware correctly uses `Serial.println()` which adds `\n`
4. **Validation is crucial:** Always check both format (isdigit) and range (0-4095)
5. **PlatformIO monitor works differently:** It handles these edge cases automatically, which is why it "just worked"

---

## Technical Specifications

### Hardware
- **MCU:** NodeMCU-32S (ESP32-D0WD-V3)
- **ADC:** 12-bit resolution (0-4095)
- **Voltage Range:** 0-3.3V with 11db attenuation
- **GPIO Pin:** 34 (ADC1_CH6)
- **Sensor:** AD8232 biopotential amplifier

### Communication
- **Baud Rate:** 115200
- **Port:** /dev/cu.usbserial-10 (macOS)
- **Protocol:** UART over USB-Serial bridge
- **Line Ending:** `\n` (LF)

### Performance
- **Target Sampling Rate:** 90 Hz
- **Actual Sampling Rate:** 91.8 Hz
- **Loop Delay:** 10ms (in ESP32 firmware)
- **Data Format:** Plain text integers, one per line

---

## Next Steps

Now that reliable serial communication is established:
1. ✅ Update `data_collector.py` with working serial configuration
2. ✅ Test complete data collection workflow (MVC + 50 samples)
3. ✅ Verify data quality for ML pipeline
4. ✅ Proceed with CS156 assignment completion

---

**Bottom Line:** The issue was a combination of improper timeout values and DTR reset behavior. The solution is to use `timeout=1`, disable DTR/RTS control, and properly validate incoming data. The working script `adc_reader.py` now reliably reads 12-bit ADC values at ~92 Hz with 100% accuracy.
