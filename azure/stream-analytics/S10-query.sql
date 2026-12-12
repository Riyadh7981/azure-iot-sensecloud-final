-- Azure Stream Analytics query template for Scenario S10.
-- Before deployment, confirm the actual input/output aliases in the Stream Analytics job.
-- Expected input JSON fields: deviceId, scenario, temperature, humidity, humidex, status, timestamp.

WITH S10Telemetry AS
(
    SELECT
        deviceId,
        scenario,
        temperature,
        humidity,
        humidex,
        status,
        timestamp AS deviceTimestamp,
        System.Timestamp() AS receivedAt
    FROM [iot-hub-input]
    WHERE scenario = 'S10'
      AND deviceId = 's10-2026512836'
)

-- Archive every valid S10 reading.
SELECT
    deviceId,
    scenario,
    temperature,
    humidity,
    humidex,
    status,
    deviceTimestamp,
    receivedAt
INTO [telemetry-archive]
FROM S10Telemetry;

-- Send only readings strictly above 60% humidity to the alert queue.
-- Exactly 60% is intentionally excluded.
SELECT
    deviceId,
    scenario,
    temperature,
    humidity,
    humidex,
    status,
    deviceTimestamp,
    receivedAt,
    'HUMIDITY_HIGH' AS alertType,
    '[S10] Terrarium ALERT' AS alertTitle
INTO [iot-alerts]
FROM S10Telemetry
WHERE humidity > 60;
