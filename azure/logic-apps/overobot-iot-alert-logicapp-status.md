# Logic App deployment status: overobot-iot-alert-logicapp

## Azure resource details

- Resource name: `overobot-iot-alert-logicapp`
- Resource group: `overobot`
- Region: `Korea Central`
- Subscription: `Azure for Students`
- Workflow type: `Stateful`
- Status: `Enabled`
- Overview definition summary supplied: `1 trigger, 0 actions`
- Runs in the last 24 hours at the time checked: 0 successful, 0 failed.

## Email alert clarification

The project owner confirms that a Gmail email alert is configured in the project. The Azure Overview summary above reports zero actions, which appears inconsistent with that confirmation. The actual Designer view should be treated as the source of truth for this specific resource's trigger, condition, and email action. Do not conclude that the project has no Gmail alert based on the Overview summary alone.

## Security

Do not commit Logic App callback URLs, SAS signatures, connection strings, access keys, or credentials to this repository. Keep them in Azure-managed configuration or another appropriate secret store.

## Verification note

Before documenting the exact workflow steps, confirm in the Logic App Designer that the Gmail email action belongs to `overobot-iot-alert-logicapp` (rather than another Logic App resource in the project). No successful or failed runs were reported in the last 24 hours at the time of the supplied Overview details.
