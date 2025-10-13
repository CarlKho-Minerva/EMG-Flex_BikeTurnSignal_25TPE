#include <Arduino.h>

const int sensorPin = 34; // GPIO 34 = ADC1_CH6

void setup()
{
  // Initialize serial communication
  Serial.begin(115200);

  // Wait for serial to be ready
  delay(1000);

  // Configure ADC
  analogReadResolution(12);       // 12-bit resolution (0-4095)
  analogSetAttenuation(ADC_11db); // Full range 0-3.3V

  // Send startup message
  Serial.println("ESP32 EMG Reader Starting...");
  Serial.println("Sensor on GPIO 34");
  delay(500);
}

void loop()
{
  // Read ADC value from sensor
  int sensorValue = analogRead(sensorPin);

  // Print the value (data collector expects just the number)
  Serial.println(sensorValue);

  // Small delay for ~90Hz sampling rate
  delay(10); // 10ms delay = ~100Hz actual rate
}