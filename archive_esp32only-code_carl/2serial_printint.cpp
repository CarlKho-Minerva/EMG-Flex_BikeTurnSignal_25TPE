#include <Arduino.h>

const int ledPin = 2;

void setup() {
  // Start serial communication at 9600 bits per second
  Serial.begin(9600);
  pinMode(ledPin, OUTPUT);
}

void loop() {
  Serial.println("Hello from the coffee shop!"); // Print a message

}