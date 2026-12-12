
#include <WiFi.h>
#include <WiFiClientSecure.h>
#include <HTTPClient.h>
#include "DHTesp.h"
#include <math.h>

// DHT22 Sensor
const int DHT_PIN = 15;
DHTesp dhtSensor;

// Paste URLs locally. Do not share these URLs.
const char* alertUrl = "PASTE_ALERT_LOGIC_APP_URL_HERE";
const char* dashboardUrl = "PASTE_DASHBOARD_LOGIC_APP_URL_HERE";

// WiFi Settings
const char* ssid = "Wokwi-GUEST";
const char* password = "";

// Send data to an Azure Logic App
void sendToAzure(const char* url, String payload) {
  WiFiClientSecure client;
  client.setInsecure();

  HTTPClient http;
  http.setTimeout(15000);

  if (http.begin(client, url)) {
    http.addHeader("Content-Type", "application/json");

    int responseCode = http.POST(payload);

    Serial.print("Azure Response: ");
    Serial.println(responseCode);

    if (responseCode > 0) {
      Serial.println(http.getString());
    } else {
      Serial.println(http.errorToString(responseCode));
    }

    http.end();
  } else {
    Serial.println("HTTPS Connection Failed!");
  }
}

void setup() {
  Serial.begin(115200);

  dhtSensor.setup(DHT_PIN, DHTesp::DHT22);

  WiFi.mode(WIFI_STA);
  WiFi.begin(ssid, password, 6);

  Serial.println("Connecting to WiFi...");

  int attempts = 0;
  while (WiFi.status() != WL_CONNECTED && attempts < 30) {
    delay(1000);
    Serial.print(".");
    attempts++;
  }

  if (WiFi.status() == WL_CONNECTED) {
    Serial.println("\nWiFi Connected!");
    Serial.println(WiFi.localIP());
  } else {
    Serial.println("\nWiFi Connection Failed!");
  }
}

void loop() {
  TempAndHumidity data = dhtSensor.getTempAndHumidity();

  if (isnan(data.temperature) || isnan(data.humidity)) {
    Serial.println("DHT22 Reading Error!");
    delay(5000);
    return;
  }

  Serial.println("----------------------");
  Serial.print("Temperature: ");
  Serial.println(data.temperature);
  Serial.print("Humidity: ");
  Serial.println(data.humidity);

  if (WiFi.status() == WL_CONNECTED) {
    String payload = "{";
    payload += "\"device\":\"ESP32\",";
    payload += "\"temperature\":";
    payload += String(data.temperature, 1);
    payload += ",\"humidity\":";
    payload += String((int)round(data.humidity));
    payload += ",\"timestamp\":\"";
    payload += String(millis());
    payload += "\"}";

    Serial.println("Sending to old Gmail alert flow...");
    sendToAzure(alertUrl, payload);

    Serial.println("Sending to new dashboard flow...");
    sendToAzure(dashboardUrl, payload);

  } else {
    Serial.println("WiFi Disconnected!");
  }

  Serial.println("----------------------");
  delay(15000);
}
