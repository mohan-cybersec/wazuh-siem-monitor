import os
import time
from typing import Any

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

load_dotenv()

API_URL = os.getenv("WAZUH_API_URL", "https://127.0.0.1:55000").rstrip("/")
API_USER = os.getenv("WAZUH_API_USER", "")
API_PASSWORD = os.getenv("WAZUH_API_PASSWORD", "")
INDEXER_URL = os.getenv("WAZUH_INDEXER_URL", "https://127.0.0.1:9200").rstrip("/")
INDEXER_USER = os.getenv("WAZUH_INDEXER_USER", "")
INDEXER_PASSWORD = os.getenv("WAZUH_INDEXER_PASSWORD", "")
VERIFY_TLS = os.getenv("VERIFY_TLS", "false").lower() == "true"
ALERT_LIMIT = max(1, min(int(os.getenv("ALERT_LIMIT", "50")), 200))

app = FastAPI(title="Wazuh SIEM Monitor", version="1.0.0")
app.mount("/static", StaticFiles(directory="web"), name="static")

_token_cache: dict[str, Any] = {"token": None, "expires": 0}


async def wazuh_token() -> str:
    if not API_USER or not API_PASSWORD:
        raise HTTPException(503, "Wazuh API credentials are not configured in the backend .env file.")
    if _token_cache["token"] and time.time() < _token_cache["expires"]:
        return _token_cache["token"]
    try:
        async with httpx.AsyncClient(verify=VERIFY_TLS, timeout=15) as client:
            response = await client.post(
                f"{API_URL}/security/user/authenticate",
                auth=(API_USER, API_PASSWORD),
            )
            response.raise_for_status()
            body = response.json()
            token = body.get("data", {}).get("token")
            if not token:
                raise ValueError("Wazuh API response did not contain a token")
            _token_cache["token"] = token
            _token_cache["expires"] = time.time() + 700
            return token
    except Exception as exc:
        raise HTTPException(502, f"Could not authenticate to Wazuh API: {type(exc).__name__}") from exc


@app.get("/")
async def home():
    return FileResponse("web/index.html")


@app.get("/api/health")
async def health():
    return {"status": "backend_running"}


@app.get("/api/agents")
async def agents():
    token = await wazuh_token()
    try:
        async with httpx.AsyncClient(verify=VERIFY_TLS, timeout=20) as client:
            response = await client.get(
                f"{API_URL}/agents",
                params={"limit": 500, "select": "id,name,ip,status,os,version,lastKeepAlive"},
                headers={"Authorization": f"Bearer {token}"},
            )
            response.raise_for_status()
            payload = response.json().get("data", {}).get("affected_items", [])
            result = []
            for item in payload:
                result.append({
                    "id": item.get("id", "—"),
                    "name": item.get("name", "Unknown"),
                    "ip": item.get("ip", "—"),
                    "status": item.get("status", "unknown"),
                    "os": (item.get("os") or {}).get("name", "—") if isinstance(item.get("os"), dict) else item.get("os", "—"),
                    "version": item.get("version", "—"),
                    "lastKeepAlive": item.get("lastKeepAlive", "—"),
                })
            return {"items": result, "total": len(result)}
    except httpx.HTTPStatusError as exc:
        raise HTTPException(502, f"Wazuh API returned HTTP {exc.response.status_code}") from exc
    except Exception as exc:
        raise HTTPException(502, f"Could not retrieve agents: {type(exc).__name__}") from exc


@app.get("/api/alerts")
async def alerts():
    if not INDEXER_USER or not INDEXER_PASSWORD:
        raise HTTPException(503, "Indexer read credentials are not configured in the backend .env file.")
    query = {
        "size": ALERT_LIMIT,
        "sort": [{"timestamp": {"order": "desc"}}],
        "query": {"match_all": {}},
        "_source": [
            "timestamp", "rule.id", "rule.level", "rule.description",
            "agent.id", "agent.name", "data.win.system.eventID",
            "data.win.eventdata.targetUserName", "full_log"
        ],
    }
    try:
        async with httpx.AsyncClient(verify=VERIFY_TLS, timeout=20) as client:
            response = await client.post(
                f"{INDEXER_URL}/wazuh-alerts-*/_search",
                auth=(INDEXER_USER, INDEXER_PASSWORD),
                json=query,
            )
            response.raise_for_status()
            hits = response.json().get("hits", {}).get("hits", [])
            items = []
            for hit in hits:
                src = hit.get("_source", {})
                rule = src.get("rule") or {}
                agent = src.get("agent") or {}
                win = (src.get("data") or {}).get("win") or {}
                system = win.get("system") or {}
                eventdata = win.get("eventdata") or {}
                items.append({
                    "timestamp": src.get("timestamp", "—"),
                    "rule_id": rule.get("id", "—"),
                    "level": rule.get("level", 0),
                    "description": rule.get("description", "Wazuh alert"),
                    "agent_id": agent.get("id", "—"),
                    "agent_name": agent.get("name", "Unknown"),
                    "event_id": system.get("eventID", "—"),
                    "username": eventdata.get("targetUserName", "—"),
                })
            return {"items": items, "total": len(items)}
    except httpx.HTTPStatusError as exc:
        raise HTTPException(502, f"Indexer returned HTTP {exc.response.status_code}; check index permissions and wazuh-alerts-* index.") from exc
    except Exception as exc:
        raise HTTPException(502, f"Could not retrieve alerts: {type(exc).__name__}") from exc
