#include <Arduino.h>

// The built-in LED on the NodeMCU-32S is connected to pin 2.
const int ledPin = 2;

void setup()
{
  // This function runs once when the ESP32 starts up.
  // We set the LED pin to be an output.
  pinMode(ledPin, OUTPUT);
}

void loop()
{
  // This function runs over and over again, forever.

  digitalWrite(ledPin, HIGH); // Turn the LED on
  delay(1000);                // Wait for 1 second (1000 milliseconds)

  digitalWrite(ledPin, LOW); // Turn the LED off
  delay(1000);               // Wait for 1 second
}