#!/usr/bin/env python3
"""
EMG Data Collection Lab Assistant
==================================
Interactive script for collecting surface EMG gesture classification training data.

This script orchestrates the data acquisition protocol for the sEMG Gesture Classification project.
It connects to an ESP32 microcontroller running firmware that streams raw ADC values from an AD8232
biopotential sensor, and guides the user through a structured experiment to capture labeled samples.

Hardware Requirements:
- NodeMCU-32S (ESP32) with 12-bit ADC
- AD8232 biopotential sensor module
- Signal connected to GPIO 34 (ADC1_CH6)
- USB connection for serial communication

Author: Carl Vincent Kho
Course: CS156 - Machine Learning
Date: October 2025
"""

import serial
import serial.tools.list_ports
import time
import random
from pathlib import Path
from typing import List, Tuple
from colorama import Fore, Style, init

# Initialize colorama for cross-platform color support
init(autoreset=True)

# ============================================================================
# CONFIGURATION
# ============================================================================

# Serial port configuration
BAUD_RATE = 115200  # Must match ESP32 firmware setting
SERIAL_PORT = (
    None  # Will auto-detect if None, or set manually (e.g., '/dev/cu.usbserial-110')
)

# Data collection parameters
NUM_SAMPLES_PER_CLASS = 40  # Number of samples to collect for each gesture class (increased from 25 to 40 for robustness)
NUM_CLASSES = 3  # Number of gesture classes (Rest, Signal, Noise)
SAMPLING_RATE = 90  # Approximate Hz (ESP32 reading rate)

# Trial durations (in seconds)
MVC_DURATION = 5.0  # Maximum Voluntary Contraction test duration
SIGNAL_DURATION = 4.5  # Duration for "Signal" gesture (wrist extension)
REST_DURATION = 5.5  # Duration for "Rest" gesture (relaxed grip)
NOISE_DURATION = 4.0  # Duration for "Noise" gesture (various non-signal movements)
COUNTDOWN_DURATION = 3  # Countdown before each trial

# Output directories
OUTPUT_DIR = Path("emg_data")
REST_DIR = OUTPUT_DIR / "label_0_rest"
SIGNAL_DIR = OUTPUT_DIR / "label_1_signal"
NOISE_DIR = OUTPUT_DIR / "label_2_noise"
MVC_FILE = OUTPUT_DIR / "mvc_value.txt"

# Noise gesture definitions - cyclist-specific movements that should NOT trigger signals
NOISE_GESTURES = [
    "Grip adjustment (squeeze handlebar then release)",
    "Finger wiggle (keep wrist stable, wiggle fingers)",
    "Thumb press (press thumb against grip)",
    "Light grip squeeze (gentle pressure increase)",
    "Pinky lift (lift pinky finger off handlebar)",
    "Index finger extension (point forward, keep wrist neutral)",
    "Fist clench (tighten all fingers, no wrist movement)",
    "Relaxed wave (slight finger flutter, minimal wrist)",
    "Handlebar tap (tap fingers on bar surface)",
    "Wrist rotation (rotate wrist side to side, no extension)",
]


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================


def find_serial_port() -> str:
    """
    Auto-detect the ESP32 serial port.

    Returns:
        str: The detected serial port path

    Raises:
        RuntimeError: If no suitable port is found
    """
    ports = serial.tools.list_ports.comports()

    # Look for common ESP32 identifiers
    esp32_keywords = ["USB", "UART", "Serial", "CP210", "CH340"]

    for port in ports:
        port_desc = str(port.description).upper()
        if any(keyword.upper() in port_desc for keyword in esp32_keywords):
            print(f"✓ Auto-detected ESP32 on port: {port.device}")
            return port.device

    # If auto-detection fails, list available ports
    if ports:
        print("\n⚠ Could not auto-detect ESP32. Available ports:")
        for i, port in enumerate(ports, 1):
            print(f"  [{i}] {port.device} - {port.description}")

        choice = input(
            f"\nSelect port number (1-{len(ports)}), or press Enter to exit: "
        ).strip()
        if choice.isdigit() and 1 <= int(choice) <= len(ports):
            selected_port = ports[int(choice) - 1].device
            print(f"✓ Using port: {selected_port}")
            return selected_port

    raise RuntimeError("No serial ports found. Please check your ESP32 connection.")


def setup_directories():
    """Create output directories if they don't exist."""
    OUTPUT_DIR.mkdir(exist_ok=True)
    REST_DIR.mkdir(exist_ok=True)
    SIGNAL_DIR.mkdir(exist_ok=True)
    NOISE_DIR.mkdir(exist_ok=True)
    print(f"✓ Output directories ready at: {OUTPUT_DIR.absolute()}")


def clear_serial_buffer(ser: serial.Serial, duration: float = 0.5):
    """
    Clear any stale data from the serial buffer.

    Args:
        ser: The serial connection
        duration: How long to read and discard data (seconds)
    """
    ser.reset_input_buffer()
    start = time.time()
    # Read and discard for the specified duration
    while (time.time() - start) < duration:
        try:
            ser.readline()  # Just discard
        except:
            pass


def collect_sample(
    ser: serial.Serial, duration: float, label: str
) -> Tuple[List[int], float]:
    """
    Collect a single sample of EMG data.

    Args:
        ser: The serial connection
        duration: How long to record (seconds)
        label: Description for display purposes

    Returns:
        Tuple of (data_points, actual_duration)
    """
    print(f"    Recording {label}...", end="", flush=True)

    data = []
    start_time = time.time()
    errors = 0
    max_errors = 10

    while (time.time() - start_time) < duration:
        try:
            # FIXED: Don't check in_waiting, just call readline() with timeout
            # The timeout=1 in serial configuration ensures readline() waits properly
            line = ser.readline().decode("utf-8", errors="ignore").strip()

            if line:  # If we got any data
                if line.isdigit():
                    value = int(line)
                    # Validate ADC range (12-bit: 0-4095)
                    if 0 <= value <= 4095:
                        data.append(value)
                        errors = 0  # Reset error counter on success
                    else:
                        errors += 1
                else:
                    # Skip non-numeric lines (like boot messages) without counting as error
                    pass

            if errors > max_errors:
                print(f"\n⚠ Too many invalid readings. Check sensor connection.")
                break

        except (serial.SerialException, UnicodeDecodeError) as e:
            errors += 1
            if errors > max_errors:
                print(f"\n⚠ Serial communication error: {e}")
                break

    actual_duration = time.time() - start_time
    print(f" Done! ({len(data)} samples in {actual_duration:.2f}s)")

    return data, actual_duration


def save_sample(data: List[int], directory: Path, sample_number: int):
    """
    Save a data sample to a text file.

    Args:
        data: List of ADC values
        directory: Target directory
        sample_number: Sample index for filename
    """
    filename = directory / f"sample_{sample_number:03d}.txt"
    with open(filename, "w") as f:
        for value in data:
            f.write(f"{value}\n")
    print(f"    ✓ Saved to: {filename.name}")


def countdown(seconds: int, message: str = "Starting in"):
    """
    Display a countdown timer.

    Args:
        seconds: Number of seconds to count down
        message: Message to display before countdown
    """
    for i in range(seconds, 0, -1):
        print(f"\r{message}: {i}s...", end="", flush=True)
        time.sleep(1)
    print("\r" + " " * 50 + "\r", end="", flush=True)  # Clear line


def print_colored_gesture(gesture_type: str, sample_num: int, total: int, instruction: str):
    """
    Print gesture prompt with color coding for easy visual identification.
    
    Args:
        gesture_type: Type of gesture ("rest", "signal", or "noise")
        sample_num: Current sample number
        total: Total samples for this class
        instruction: Instruction text to display
    """
    if gesture_type == "rest":
        color = Fore.BLUE
        label = "REST"
    elif gesture_type == "signal":
        color = Fore.RED
        label = "SIGNAL"
    else:  # noise
        color = Fore.YELLOW
        label = "NOISE"
    
    print(f"{color}{label} gesture (sample {sample_num}/{total}){Style.RESET_ALL}")
    print(f"    → {instruction}")


# ============================================================================
# MAIN EXPERIMENT PROTOCOLS
# ============================================================================


def run_mvc_calibration(ser: serial.Serial) -> int:
    """
    Run the Maximum Voluntary Contraction (MVC) calibration test.

    This establishes a subject-specific baseline for signal normalization.

    Args:
        ser: The serial connection

    Returns:
        int: The peak MVC value
    """
    print("\n" + "=" * 70)
    print("PHASE 1: MAXIMUM VOLUNTARY CONTRACTION (MVC) CALIBRATION")
    print("=" * 70)
    print("\nThis test establishes your personal maximum signal strength.")
    print("\nInstructions:")
    print("  1. Rest your forearm on a flat surface, palm down")
    print("  2. When prompted, perform a MAXIMUM wrist and finger extension")
    print("  3. Hold the contraction as hard as you can for 5 seconds")
    print("  4. Keep breathing normally during the test")

    input("\nPress [ENTER] when ready to begin...")

    clear_serial_buffer(ser)
    countdown(COUNTDOWN_DURATION, "MVC test starting in")

    print("\n>>> EXTEND YOUR WRIST NOW! HOLD IT! <<<")
    mvc_data, _ = collect_sample(ser, MVC_DURATION, "MVC test")

    if not mvc_data:
        print("⚠ No data collected. Check your sensor connection!")
        return 0

    mvc_value = max(mvc_data)
    print(f"\n✓ MVC calibration complete! Peak value: {mvc_value} ADC units")

    # Save MVC value
    with open(MVC_FILE, "w") as f:
        f.write(f"{mvc_value}\n")
    print(f"✓ MVC value saved to: {MVC_FILE.name}")

    return mvc_value


def run_data_collection(ser: serial.Serial, mvc_value: int):
    """
    Run the main randomized data collection protocol for three-class system.

    Args:
        ser: The serial connection
        mvc_value: The MVC reference value
    """
    print("\n" + "=" * 70)
    print(f"PHASE 2: GESTURE DATA COLLECTION ({NUM_CLASSES}-CLASS SYSTEM)")
    print("=" * 70)
    print(f"\nYou will now record {NUM_SAMPLES_PER_CLASS * NUM_CLASSES} samples:")
    print(f"  • {Fore.BLUE}{NUM_SAMPLES_PER_CLASS} 'Rest' gestures{Style.RESET_ALL} (relaxed grip)")
    print(f"  • {Fore.RED}{NUM_SAMPLES_PER_CLASS} 'Signal' gestures{Style.RESET_ALL} (wrist extension)")
    print(f"  • {Fore.YELLOW}{NUM_SAMPLES_PER_CLASS} 'Noise' gestures{Style.RESET_ALL} (various non-signal movements)")
    print("\nSamples will be collected in RANDOM order to prevent anticipation bias.")
    print("\nGesture Instructions:")
    print(
        f"  {Fore.BLUE}'Rest':{Style.RESET_ALL} Maintain a relaxed, neutral grip (like holding a bicycle handlebar)"
    )
    print(
        f"  {Fore.RED}'Signal':{Style.RESET_ALL} Smoothly extend your wrist and fingers, hold briefly, then relax"
    )
    print(
        f"  {Fore.YELLOW}'Noise':{Style.RESET_ALL} Perform the prompted movement (e.g., grip adjustment, finger wiggle)"
    )
    print("\nNoise gestures help the model distinguish intentional signals from:")
    print("  - Handlebar grip adjustments")
    print("  - Natural hand/finger movements while riding")
    print("  - Partial or incomplete signal attempts")

    # Create randomized trial list
    trials = []
    for i in range(NUM_SAMPLES_PER_CLASS):
        trials.append(("rest", i + 1, None))
        trials.append(("signal", i + 1, None))
        # For noise trials, randomly select a noise gesture for each sample
        noise_gesture = random.choice(NOISE_GESTURES)
        trials.append(("noise", i + 1, noise_gesture))

    random.shuffle(trials)

    input("\nPress [ENTER] to begin data collection...")

    rest_count = 0
    signal_count = 0
    noise_count = 0

    for trial_num, trial_data in enumerate(trials, 1):
        gesture_type, sample_num, noise_instruction = trial_data
        
        print(f"\n{'─' * 70}")
        print(f"Trial {trial_num}/{len(trials)}: ", end="")

        if gesture_type == "rest":
            print_colored_gesture("rest", sample_num, NUM_SAMPLES_PER_CLASS, 
                                "Maintain a relaxed, neutral grip")
            countdown(COUNTDOWN_DURATION)

            data, _ = collect_sample(ser, REST_DURATION, "Rest")
            if data:
                save_sample(data, REST_DIR, sample_num)
                rest_count += 1

        elif gesture_type == "signal":
            print_colored_gesture("signal", sample_num, NUM_SAMPLES_PER_CLASS,
                                "Smoothly extend wrist and fingers, hold, then relax")
            countdown(COUNTDOWN_DURATION)

            data, _ = collect_sample(ser, SIGNAL_DURATION, "Signal")
            if data:
                save_sample(data, SIGNAL_DIR, sample_num)
                signal_count += 1

        else:  # noise
            print_colored_gesture("noise", sample_num, NUM_SAMPLES_PER_CLASS,
                                noise_instruction)
            countdown(COUNTDOWN_DURATION)

            data, _ = collect_sample(ser, NOISE_DURATION, "Noise")
            if data:
                save_sample(data, NOISE_DIR, sample_num)
                noise_count += 1

        # Brief rest between trials
        time.sleep(1)

    print("\n" + "=" * 70)
    print("DATA COLLECTION COMPLETE!")
    print("=" * 70)
    print(f"\n✓ Collected {Fore.BLUE}{rest_count} Rest samples{Style.RESET_ALL} → {REST_DIR}")
    print(f"✓ Collected {Fore.RED}{signal_count} Signal samples{Style.RESET_ALL} → {SIGNAL_DIR}")
    print(f"✓ Collected {Fore.YELLOW}{noise_count} Noise samples{Style.RESET_ALL} → {NOISE_DIR}")
    print(f"✓ MVC reference value: {mvc_value} → {MVC_FILE}")
    print(f"\nTotal dataset size: {rest_count + signal_count + noise_count} samples")
    print(f"\nYour data is ready for multi-class model training in the Jupyter Notebook!")


# ============================================================================
# MAIN EXECUTION
# ============================================================================


def main():
    """Main execution function."""
    print("\n" + "=" * 70)
    print("EMG DATA COLLECTION LAB ASSISTANT")
    print(f"sEMG Gesture Classification for Bicycle Turn Signals ({NUM_CLASSES}-CLASS)")
    print("=" * 70)
    print("\nThis script will guide you through:")
    print("  1. MVC (Maximum Voluntary Contraction) calibration")
    print(f"  2. Randomized collection of {NUM_SAMPLES_PER_CLASS * NUM_CLASSES} gesture samples")
    print(f"     ({NUM_SAMPLES_PER_CLASS} Rest + {NUM_SAMPLES_PER_CLASS} Signal + {NUM_SAMPLES_PER_CLASS} Noise)")
    print("\nEstimated time: ~45-60 minutes")

    # Setup
    print("\n" + "─" * 70)
    print("SETUP")
    print("─" * 70)

    setup_directories()

    # Connect to serial port
    global SERIAL_PORT
    if SERIAL_PORT is None:
        try:
            SERIAL_PORT = find_serial_port()
        except RuntimeError as e:
            print(f"\n✗ Error: {e}")
            print("\nTroubleshooting:")
            print("  1. Check that your ESP32 is connected via USB")
            print("  2. Ensure the ESP32 firmware is uploaded and running")
            print("  3. Try setting SERIAL_PORT manually at the top of this script")
            return

    print(f"\nConnecting to {SERIAL_PORT} at {BAUD_RATE} baud...", end="", flush=True)

    try:
        # PROVEN WORKING CONFIGURATION (from debugging session Oct 10, 2025)
        # timeout=1 ensures readline() waits for complete \n-terminated lines
        # dsrdtr=False and rtscts=False prevent ESP32 reset via DTR pin
        ser = serial.Serial(
            SERIAL_PORT,
            BAUD_RATE,
            timeout=1,
            dsrdtr=False,
            rtscts=False
        )

        # Explicitly prevent control signals that could reset ESP32
        ser.dtr = False
        ser.rts = False

        # Allow ESP32 to stabilize after connection
        time.sleep(2)

        print(" Connected!")

        # DON'T clear buffer immediately - let data accumulate
        # Just wait a moment for data to start flowing
        time.sleep(1)

        # Check if we're receiving data (longer test duration)
        print("\nVerifying data stream...", end="", flush=True)
        test_data, _ = collect_sample(ser, duration=2.0, label="test")

        if len(test_data) < 10:
            print("\n\n⚠ WARNING: Very few data points received!")
            print(
                "   Make sure your ESP32 firmware is running and printing ADC values."
            )
            response = input("   Continue anyway? (y/N): ").strip().lower()
            if response != "y":
                print("Exiting.")
                ser.close()
                return
        else:
            print(f" OK! ({len(test_data)} samples/sec)")

        # Run experiment protocols
        mvc_value = run_mvc_calibration(ser)

        if mvc_value > 0:
            run_data_collection(ser, mvc_value)
        else:
            print("\n✗ MVC calibration failed. Cannot proceed with data collection.")

        ser.close()
        print("\n✓ Serial connection closed.")

    except serial.SerialException as e:
        print(f"\n✗ Serial port error: {e}")
        print("\nMake sure:")
        print("  1. The correct port is specified")
        print("  2. No other program is using the serial port")
        print("  3. You have permission to access the port")
    except KeyboardInterrupt:
        print("\n\n⚠ Experiment interrupted by user.")
        if "ser" in locals() and ser.is_open:
            ser.close()
            print("✓ Serial connection closed.")
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        import traceback

        traceback.print_exc()


if __name__ == "__main__":
    main()
