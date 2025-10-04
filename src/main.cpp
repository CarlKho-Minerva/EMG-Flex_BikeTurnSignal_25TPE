#include <Arduino.h>
#include <WiFi.h>
#include <ArduinoOTA.h>

// --- WiFi Credentials ---
const char *ssid = "HHZ552";
const char *password = "haohaozu";

// --- Sensor Pin ---
const int sensorPin = 34; // This is the GPIO pin connected to the AD8232 OUTPUT

void setup()
{
  Serial.begin(9600);

  // --- Connect to WiFi (for OTA) ---
  WiFi.mode(WIFI_STA);
  WiFi.begin(ssid, password);
  while (WiFi.waitForConnectResult() != WL_CONNECTED)
  {
    Serial.println("Connection Failed! Rebooting...");
    delay(5000);
    ESP.restart();
  }

  // --- Start the OTA server ---
  ArduinoOTA.begin();

  Serial.println("Ready to read EMG signal!");
  Serial.print("IP address: ");
  Serial.println(WiFi.localIP());
}

void loop()
{
  // Read the raw analog value from the sensor
  int sensorValue = analogRead(sensorPin);

  // Print the value to the Serial Monitor so we can see it
  Serial.println(sensorValue);

  // A small delay to keep the readings stable
  delay(10);

  // --- This is required to handle OTA requests ---
  ArduinoOTA.handle();
}