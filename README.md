# Wazuh SIEM Monitor — Website + Android starter

This is a starter application that reads real data from an existing Wazuh deployment.
It includes:
- Responsive web dashboard
- Agent list and online/offline counts
- Recent Wazuh alerts and severity
- Automatic refresh every 15 seconds
- Android WebView wrapper source

## Important architecture and security
The browser and Android app call this backend only. Wazuh API and Indexer credentials stay on the Ubuntu server in `.env`; do not put them in JavaScript or the Android app.

Do not expose Wazuh ports 55000 or 9200 directly to the public internet. Put this backend behind HTTPS and restrict access to trusted users/network. For a real 30-PC deployment, use a dedicated Ubuntu host with a stable LAN IP and configure each agent to reach it.

## 1. Configure on Ubuntu
Copy this folder to Ubuntu, then:

```bash
cd wazuh-siem-monitor
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
nano .env
```

Set:
- `WAZUH_API_URL` to your Wazuh manager API, commonly `https://127.0.0.1:55000`
- `WAZUH_API_USER` and `WAZUH_API_PASSWORD` to the API credentials configured for your Wazuh deployment
- `WAZUH_INDEXER_URL` commonly `https://127.0.0.1:9200`
- `WAZUH_INDEXER_USER` and `WAZUH_INDEXER_PASSWORD` to an Indexer account allowed to read `wazuh-alerts-*`

Use the actual credentials configured on your system. Do not reuse the dashboard's `kibanaserver` service account as an app login.
`VERIFY_TLS=false` is convenient for a lab with self-signed certificates, but for production install/trust the CA and set it to `true`.

## 2. Start
```bash
uvicorn backend.main:app --host 0.0.0.0 --port 8080
```
Open `http://UBUNTU-LAN-IP:8080` from a computer on the same LAN.
This HTTP example is for an isolated lab only. Before using it beyond a trusted lab LAN, configure HTTPS and authentication.

## 3. Android
The `android/` folder contains a minimal Android Studio WebView wrapper. Open the `android` folder in Android Studio, change `SERVER_URL` in `MainActivity.kt` to your secured backend URL, then build an APK.
The Android wrapper requires the website/backend to be reachable from the phone. `localhost` on the phone means the phone itself, not the Ubuntu server.
For an easier no-APK option, open the HTTPS website in Chrome on Android and use **Add to Home screen**.

## API notes
- Agent inventory comes from the Wazuh Manager API.
- Alerts are read from the Wazuh Indexer `wazuh-alerts-*` index.
- The dashboard polls the backend every 15 seconds. This is near-real-time polling, not a push/WebSocket stream.
- If your Wazuh version or index naming differs, adjust the query in `backend/main.py`.
- This starter has no user login yet. Add authentication (e.g. reverse-proxy SSO or app login) before exposing it to other networks.
