#include <Arduino.h>
#include <WiFi.h>
#include <ArduinoOTA.h>

// --- WiFi Credentials ---
const char *ssid = "HHZ552";
const char *password = "haohaozu";

const int ledPin = 2;

void setup()
{
  Serial.begin(9600);
  pinMode(ledPin, OUTPUT);

  // --- Connect to WiFi ---
  Serial.println("Booting");
  WiFi.mode(WIFI_STA);
  WiFi.begin(ssid, password);
  while (WiFi.waitForConnectResult() != WL_CONNECTED)
  {
    Serial.println("Connection Failed! Rebooting...");
    delay(5000);
    ESP.restart();
  }
  Serial.println("Ready");
  Serial.print("IP address: ");
  Serial.println(WiFi.localIP());

  // --- Start the OTA server ---
  ArduinoOTA.begin();
}

void loop() {
  // This is your main code
  Serial.println("Hello from the AIR! OTA is working!"); // CHANGED!

  // This is required to handle OTA requests
  ArduinoOTA.handle();
}