# Gmail alert workflow: overobot-gmail-alert

## Azure resource

- Logic App name: `overobot-gmail-alert`
- Resource group: `overobot` (as identified by the project owner)
- Purpose: Send Gmail email notifications for the IoT monitoring project.

## Workflow structure

The previously shared Logic App Designer screenshot for the Gmail alert showed:

1. **When an HTTP request is received** — trigger.
2. **Condition** — evaluates the incoming request.
3. **Send email (V2)** — email action on the True branch.
4. The False branch has no actions.

The exact condition expression, email recipient, message content, and trigger schema are not documented here because they have not been verified from the workflow definition.

## Security

Never commit the full HTTP trigger callback URL, its `sig` parameter, Gmail credentials, connector tokens, or other secrets. Keep these in Azure-managed configuration or an appropriate secret store.

## Verification

The project owner confirmed that the Gmail alert is configured in `overobot-gmail-alert`. This is a separate Logic App from `overobot-iot-alert-logicapp`.
