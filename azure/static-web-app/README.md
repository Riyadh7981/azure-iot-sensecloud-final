# Static Web App Dashboard

This folder contains a sanitized copy of the ESP32 temperature and humidity dashboard source used by the Azure Static Web App.

## Source and deployment

- Original live repository: https://github.com/Riyadh7981/esp32-iot-dashboard
- Azure Static Web App: `esp32-iot-dashboard-riyadh`
- **Live dashboard:** https://gray-mud-0b3582e00.5.azurestaticapps.net
- Front-end file: `index.html`
- Dashboard reads JSON fields named `temperature` and `humidity` from an HTTP GET endpoint.
- The browser refreshes the readings every 5 seconds and keeps the latest 20 points in the temperature and humidity charts.

## API endpoint security

The signed Logic App URL has intentionally been removed from this copy. The placeholder in `index.html` must not be replaced with a signed URL in a public Git repository.

For a production deployment, prefer an authenticated backend/API proxy so the browser does not expose a Logic App signature. If you use a temporary classroom-demo endpoint, keep it out of source control and rotate the signature after exposure.

## Important

This is a sanitized source copy for documentation and project hand-in. It does not change the existing live Static Web App or its original private repository.
