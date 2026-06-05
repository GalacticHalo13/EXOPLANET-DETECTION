An open-source hardware and software pipeline designed to simulate and detect exoplanet transits using an Arduino photometer and a live-updating Python dashboard. This project uses a Light Dependent Resistor (LDR) to measure light intensity (flux). When an object passes in front of your light source, the system detects the drop in brightness—mimicking the Transit Method used by space telescopes like Kepler and TESS.

Hardware Requirements & Wiring

1. Arduino UNO (or CH340 clone)

2. LDR (Photoresistor)

3. $10\text{k}\Omega$ Resistor

4. Jumper wires & Breadboard

5. A constant light source (e.g., a desk lamp or flashlight)

Connections

Connect one leg of the LDR to the $5\text{V}$ pin on the Arduino.Connect the other leg of the LDR to Arduino Analog Pin A0.Connect one leg of the $10\text{k}\Omega$ resistor to Arduino Analog Pin A0.Connect the remaining leg of the resistor to the Arduino GND pin.

Arduino Deployment

Open arduino.cpp in your Arduino IDE. Connect your Arduino board to your computer using a USB cable. Select the correct COM Port and Board type from the IDE menus, then upload the firmware. The built-in LED on Pin 13 will begin to flash rapidly to confirm data is actively transmitting.

Running the Observatory

Open observatory.py in a text editor and update the PORT variable to match your specific Arduino connection (e.g., 'COM7' on Windows or '/dev/ttyUSB0' on Linux/macOS). Launch the Python script from your terminal to initialize the data stream and open the live dashboard:
