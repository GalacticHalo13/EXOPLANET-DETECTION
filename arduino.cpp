/* * LDR Photometry for Transit Analysis 
 * Target: Arduino UNO (CH340)
 */

const int ldrPin = A0; 
const int ledPin = 13;

void setup() {
  // 9600 is the most stable speed for CH340 clones
  Serial.begin(9600);
  pinMode(ledPin, OUTPUT);
  
  // Wait for Serial to be ready
  while (!Serial) { ; } 
}

void loop() {
  int val = analogRead(ldrPin);
  
  // Send data to Python
  Serial.println(val);
  
  // Visual indicator: LED blinks while sending
  digitalWrite(ledPin, HIGH);
  delay(25); // Short blink
  digitalWrite(ledPin, LOW);
  
  // Total delay of 100ms = 10 samples per second (10Hz)
  delay(75); 
}