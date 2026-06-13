#include <Servo.h>

// ── Pin definitions ──────────────────────────
const int irSensor    = 2;   // IR proximity sensor
const int metalSensor = 3;   // Metal/inductive sensor
const int rainSensor  = A3;  // Moisture/rain sensor (analog)

// ── Servos ────────────────────────────────────
Servo cottonServo;   // Bin 1 — wet cotton
Servo syringeServo;  // Bin 2 — syringe

// ── Threshold: below this = wet ──────────────
const int wetThreshold = 600;

// ── Servo positions ───────────────────────────
const int SERVO_OPEN  = 90;
const int SERVO_CLOSE = 0;

void setup() {
  Serial.begin(9600);

  pinMode(irSensor,    INPUT);
  pinMode(metalSensor, INPUT);

  cottonServo.attach(9);
  syringeServo.attach(10);

  cottonServo.write(SERVO_CLOSE);
  syringeServo.write(SERVO_CLOSE);

  Serial.println("HSP Waste System Ready");
}

void loop() {
  int irState    = digitalRead(irSensor);    // LOW = object detected
  int metalState = digitalRead(metalSensor); // LOW = metal detected
  int rainValue  = analogRead(rainSensor);   // lower = wetter

  // Debug output
  Serial.print("IR: ");    Serial.print(irState);
  Serial.print("  Metal: "); Serial.print(metalState);
  Serial.print("  Rain: ");  Serial.println(rainValue);

  // Only process when IR detects an object
  if (irState == LOW) {

    // Priority 1: Wet cotton (moisture check comes first)
    if (rainValue < wetThreshold) {
      Serial.println("Wet Cotton Detected");
      cottonServo.write(SERVO_OPEN);
      delay(2000);
      cottonServo.write(SERVO_CLOSE);
      delay(1000);
    }

    // Priority 2: Syringe (metal detected, not wet)
    else if (metalState == LOW) {
      Serial.println("Syringe Detected");
      syringeServo.write(SERVO_OPEN);
      delay(2000);
      syringeServo.write(SERVO_CLOSE);
      delay(1000);
    }

    // Priority 3: Other waste
    else {
      Serial.println("Other Waste");
    }

    delay(500); // debounce after any detection
  }

  delay(200); // main loop polling rate
}
