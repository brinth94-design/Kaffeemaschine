// ------------------------------------------------------------
// Kaffeemaschine - Sensorsteuerung mit Arduino
// ------------------------------------------------------------
// Liest Temperatur und Füllstand aus und steuert Wasserpumpe
// ------------------------------------------------------------

#define PIN_TEMP A0           // Temperatursensor (z. B. LM35)
#define PIN_FUELLSTAND A1     // Füllstandssensor
#define PIN_PUMPE 8            // Relais / MOSFET für Pumpe

// Schwellenwerte
const float TEMP_MIN = 50.0;   // °C
const float TEMP_MAX = 100.0;  // °C
const int FUELL_MIN = 300;     // minimaler analoger Wert für Füllstand (0–1023)

void setup() {
  Serial.begin(9600);
  pinMode(PIN_PUMPE, OUTPUT);
  digitalWrite(PIN_PUMPE, LOW);  // Pumpe aus
  Serial.println("Kaffeemaschinen-Steuerung gestartet");
}

void loop() {
  // Sensorwerte lesen
  int rawTemp = analogRead(PIN_TEMP);
  int rawFuellstand = analogRead(PIN_FUELLSTAND);

  // Temperatur berechnen (für LM35: 10 mV/°C)
  float spannung = (rawTemp / 1023.0) * 5.0; // Spannung in Volt
  float temperatur = spannung * 100.0;       // °C

  // Füllstand (vereinfacht als Prozentwert)
  float fuellstand_prozent = (rawFuellstand / 1023.0) * 100.0;

  // Werte ausgeben
  Serial.print("Temperatur: ");
  Serial.print(temperatur);
  Serial.print(" °C | Füllstand: ");
  Serial.print(fuellstand_prozent);
  Serial.println(" %");

  // Bedingung prüfen
  if (temperatur >= TEMP_MIN && temperatur <= TEMP_MAX && rawFuellstand > FUELL_MIN) {
    digitalWrite(PIN_PUMPE, HIGH); // Pumpe ein
    Serial.println("➡️  Pumpe EIN (Bedingungen erfüllt)");
  } else {
    digitalWrite(PIN_PUMPE, LOW);  // Pumpe aus
    Serial.println("⛔  Pumpe AUS (Bedingungen nicht erfüllt)");
  }

  delay(1000); // 1 Sekunde warten
}
