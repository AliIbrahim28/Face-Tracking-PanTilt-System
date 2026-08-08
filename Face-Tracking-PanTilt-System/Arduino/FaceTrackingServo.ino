#include <Servo.h>

Servo panServo;   // Servo for Pan
Servo tiltServo;  // Servo for Tilt

int panPos = 0;   // Starting position for Pan
int tiltPos = 0;  // Starting position for Tilt

void setup() {
  panServo.attach(4);   // Connect Pan servo to pin 9
  tiltServo.attach(2); // Connect Tilt servo to pin 10
}

void loop() {
  // Pan servo sweep from 0 to 180 and back
  for (panPos = 0; panPos <= 180; panPos += 1) {
    panServo.write(panPos);
    tiltServo.write(map(panPos, 0, 180, 0, 90)); // Tilt moves along with pan
    delay(5); // adjust speed
  }
  
  for (panPos = 180; panPos >= 0; panPos -= 1) {
    panServo.write(panPos);
    tiltServo.write(map(panPos, 0, 180, 90, 0)); // Tilt moves opposite
    delay(5); // adjust speed
  }
}

