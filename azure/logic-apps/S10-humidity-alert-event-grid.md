# S10 Humidity Alert — Event Grid and Logic App Configuration

## Scenario rule

Send an email only when the S10 telemetry humidity value is strictly greater than 60%.

Event Grid advanced filter supplied by the scenario card:

| Field | Value |
|---|---|
| Filter type | NumberGreaterThan |
| Data field | `data.body.humidity` |
| Threshold | `60` |

A value of exactly 60 does not trigger this rule.

## Required event path

```text
IoT Hub telemetry
  → Event Grid event subscription
  → Advanced filter: data.body.humidity > 60
  → overobot-gmail-alert Logic App HTTP trigger
  → Condition (defensive validation)
  → Send email (V2)
```

The exact event schema and endpoint delivery contract must match the Event Grid event source configured in Azure. If the event body is wrapped differently, adjust the advanced filter path to the actual event schema rather than assuming this path works unchanged.

## Email subject

```text
[S10] Terrarium ALERT: <temperature> C, <humidity> %
```

## Reliability and security notes

- Keep the Logic App HTTP callback URL private; it contains a signed `sig` value.
- Do not commit callback URLs, keys, or credentials.
- Add a 10-minute suppression/cooldown to avoid repeated humidity emails if required by the deployed workflow design.
- The existing observed `overobot-gmail-alert` workflow has an HTTP request trigger, a Condition, and Send email (V2) in its True branch. Its exact condition expression and Event Grid subscription wiring have not yet been verified.
- This file records the target configuration; it is not proof that the Event Grid subscription is deployed or delivering events.
