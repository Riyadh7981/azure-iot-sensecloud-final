#include <WiFi.h>
#include <WiFiClientSecure.h>
#include <HTTPClient.h>
#include "DHTesp.h"
#include <math.h>

// Scenario S10 — Gecko Terrarium
// Sensor wiring: DHT22 DATA -> GPIO 15, VCC -> 3V3, GND -> GND.
static const int DHT_PIN = 15;
static const unsigned long SEND_INTERVAL_MS = 30000UL;
static const char* DEVICE_ID = "s10-2026512836";
static const char* SCENARIO = "S10";

DHTesp dhtSensor;

// Configure these privately for your own test environment.
// Do not put real signed Logic App URLs or credentials in GitHub.
const char* alertUrl = "PASTE_ALERT_LOGIC_APP_URL_HERE";
const char* dashboardUrl = "PASTE_DASHBOARD_LOGIC_APP_URL_HERE";

// Wokwi guest Wi-Fi
const char* ssid = "Wokwi-GUEST";
const char* password = "";

float calculateHumidex(float temperatureC, float relativeHumidity) {
  const float exponent = (7.5f * temperatureC) / (237.7f + temperatureC);
  const float vaporPressure = 6.112f * powf(10.0f, exponent) * relativeHumidity / 100.0f;
  return temperatureC + 0.5555f * (vaporPressure - 10.0f);
}

const char* humidexStatus(float humidex) {
  if (humidex < 30.0f) return "COLD";
  if (humidex < 42.0f) return "COMFORT";
  return "HEAT STRESS";
}

void sendToAzure(const char* url, const String& payload) {
  if (url == nullptr || String(url).length() == 0 ||
      String(url).startsWith("PASTE_")) {
    Serial.println("Endpoint placeholder: skipping HTTP POST.");
    return;
  }

  WiFiClientSecure client;
  client.setInsecure(); // Wokwi demonstration only; use certificate validation in production.
  HTTPClient http;
  http.setTimeout(15000);

  if (http.begin(client, url)) {
    http.addHeader("Content-Type", "application/json");
    const int responseCode = http.POST(payload);
    Serial.printf("HTTP response: %d\n", responseCode);
    if (responseCode > 0) Serial.println(http.getString());
    else Serial.println(http.errorToString(responseCode));
    http.end();
  } else {
    Serial.println("HTTPS connection could not be started.");
  }
}

void setup() {
  Serial.begin(115200);
  dhtSensor.setup(DHT_PIN, DHTesp::DHT22);

  WiFi.mode(WIFI_STA);
  WiFi.begin(ssid, password, 6);
  Serial.print("Connecting to Wokwi Wi-Fi");

  int attempts = 0;
  while (WiFi.status() != WL_CONNECTED && attempts < 30) {
    delay(500);
    Serial.print(".");
    attempts++;
  }

  if (WiFi.status() == WL_CONNECTED) {
    Serial.printf("\nWi-Fi connected. IP: %s\n", WiFi.localIP().toString().c_str());
  } else {
    Serial.println("\nWi-Fi connection failed; sensor readings will continue locally.");
  }
}

void loop() {
  const TempAndHumidity reading = dhtSensor.getTempAndHumidity();

  if (isnan(reading.temperature) || isnan(reading.humidity)) {
    Serial.println("DHT22 reading error.");
    delay(2000);
    return;
  }

  const float temperature = reading.temperature;
  const float humidity = reading.humidity;
  const float humidex = roundf(calculateHumidex(temperature, humidity) * 100.0f) / 100.0f;
  const char* status = humidexStatus(humidex);

  Serial.println("\n--- Scenario S10 telemetry ---");
  Serial.printf("Device: %s | Scenario: %s\n", DEVICE_ID, SCENARIO);
  Serial.printf("Temperature: %.2f C | Humidity: %.2f %%\n", temperature, humidity);
  Serial.printf("Humidex: %.2f | Status: %s\n", humidex, status);

  if (WiFi.status() == WL_CONNECTED) {
    String payload = "{";
    payload += "\"deviceId\":\"" + String(DEVICE_ID) + "\",";
    payload += "\"scenario\":\"" + String(SCENARIO) + "\",";
    payload += "\"temperature\":" + String(temperature, 2) + ",";
    payload += "\"humidity\":" + String(humidity, 2) + ",";
    payload += "\"humidex\":" + String(humidex, 2) + ",";
    payload += "\"status\":\"" + String(status) + "\",";
    payload += "\"timestamp\":" + String((unsigned long)millis());
    payload += "}";

    Serial.println("Telemetry JSON:");
    Serial.println(payload);

    // These are demonstration HTTP workflow endpoints. The full IoT Hub
    // ingestion route must be configured in Azure using private credentials.
    sendToAzure(alertUrl, payload);
    sendToAzure(dashboardUrl, payload);
  } else {
    Serial.println("Wi-Fi disconnected; telemetry was not sent.");
  }

  delay(SEND_INTERVAL_MS);
}
