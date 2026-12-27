
# Wazuh SIEM Monitor

A cybersecurity monitoring project that integrates Wazuh SIEM with a web dashboard and an Android application to provide visibility into endpoint status and security alerts.

## Project Overview

Wazuh SIEM Monitor provides a centralized, read-only monitoring interface for information collected by a Wazuh deployment.

The application retrieves endpoint information through the Wazuh API and security alerts through the Wazuh Indexer.

## Architecture

```text
       Android Application
          (Kotlin WebView)
                 |
                 v
          Web Dashboard
       (HTML, CSS, JavaScript)
                 |
                 v
          Python Backend
              FastAPI
                 |
          +------+------+
          |             |
          v             v
       Wazuh API    Wazuh Indexer
          |             |
          v             v
       Agents      Security Alerts
```

## Features

### Endpoint Monitoring
- View registered Wazuh agents.
- Monitor active and disconnected agents.
- View IP addresses and operating systems.
- Search endpoints by name, IP, or ID.
- View last keepalive information.

### Security Alert Monitoring
- Retrieve recent alerts from Wazuh Indexer.
- Display alert severity levels.
- View rule IDs and descriptions.
- View associated agent and event information.
- Automatically refresh dashboard data every 15 seconds.

### Android Application
- Android application developed using Kotlin.
- Uses WebView to display the monitoring dashboard.
- Supports JavaScript and browser storage.
- Supports back navigation.

### Backend
- FastAPI-based REST API.
- Wazuh API authentication.
- Token caching.
- Configurable alert limit.
- Environment-based configuration.
- API error handling.

## Technologies Used

| Technology | Purpose |
|---|---|
| Wazuh SIEM | Security monitoring |
| Python | Backend development |
| FastAPI | REST API |
| HTTPX | HTTP communication |
| HTML | Dashboard structure |
| CSS | Dashboard styling |
| JavaScript | Dashboard functionality |
| Kotlin | Android application |
| Uvicorn | Backend server |
| GitHub | Version control |

## Project Structure

```text
wazuh-siem-monitor/
│
├── android/
│   ├── build.gradle
│   ├── settings.gradle
│   └── app/
│       ├── build.gradle
│       └── src/main/
│           ├── AndroidManifest.xml
│           └── java/com/example/wazuhsiem/
│               └── MainActivity.kt
│
├── backend/
│   ├── main.py
│   └── __init__.py
│
├── web/
│   ├── app.js
│   ├── index.html
│   ├── style.css
│   ├── manifest.webmanifest
│   └── sw.js
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Web dashboard |
| GET | `/api/health` | Backend health status |
| GET | `/api/agents` | Retrieve Wazuh agents |
| GET | `/api/alerts` | Retrieve security alerts |

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/mohan-cybersec/wazuh-siem-monitor.git
cd wazuh-siem-monitor
```

### 2. Create a Python virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy the example configuration:

```powershell
Copy-Item .env.example .env
```

Edit `.env` and provide your Wazuh API and Indexer credentials.

Use read-only Indexer credentials where possible.

For production, enable TLS verification and use trusted certificates.

### 5. Start the backend

Run from the project root:

```bash
uvicorn backend.main:app --host 0.0.0.0 --port 8000
```

### 6. Open the dashboard

Open:

```text
http://127.0.0.1:8000
```

The Wazuh API and Indexer must be reachable from the backend server.

## Security Notes

- Never commit `.env` files or real credentials.
- Use trusted TLS certificates in production.
- Restrict access to the backend and dashboard.
- Use appropriately restricted Wazuh API and Indexer accounts.
- This project provides monitoring and visibility; it does not automatically block attacks.

## Future Improvements

- Advanced alert filtering.
- Security event visualization and charts.
- Improved authentication and access control.
- Secure Android server configuration.
- Enhanced mobile dashboard experience.
- Deployment documentation.

## Project Status

Development in progress.

## License

See the repository license file, if provided.
