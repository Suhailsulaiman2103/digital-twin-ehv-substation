# EHV Substation Digital Twin — SIH 2025
## Project Structure

```
digital_twin_project/
├── backend/
│   ├── main.py            ← FastAPI backend (all sensor APIs)
│   └── requirements.txt   ← Python dependencies
└── frontend/
    └── index.html         ← Dashboard (fetches from backend)
```

---

## ▶️ How to Run

### Step 1 — Install Python dependencies

Open a terminal in the `backend/` folder:

```bash
pip install -r requirements.txt
```

### Step 2 — Start the FastAPI server

```bash
uvicorn main:app --reload
```

The API will start at: **http://127.0.0.1:8000**

You can view all API docs at: **http://127.0.0.1:8000/docs**

### Step 3 — Open the Frontend

Open `frontend/index.html` in your browser.
> Right-click → Open with Live Server (VS Code) OR just double-click the file.

The dashboard will automatically fetch live data from the backend every 2 seconds.

---

## 📡 API Endpoints

| Endpoint | Description | Interval |
|---|---|---|
| `GET /api/telemetry` | Voltage, load, freq, temp, lag | 2s |
| `GET /api/circuit-breakers` | Status of all 12 CBs | on demand |
| `GET /api/equipment-health` | Health index for 6 equipment | 10s |
| `GET /api/alarms` | Active alarms and events | 5s |
| `GET /api/power-flow` | Bus MW/MVAR/voltage data | on demand |
| `GET /api/environment` | Temp, humidity, wind, solar | on demand |
| `GET /api/load-profile` | 24h load, voltage, reactive | on demand |
| `GET /api/system-health-index` | Radar chart values | on demand |
| `GET /api/overview` | KPI summary cards | on demand |

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Frontend | HTML5, CSS3, Vanilla JavaScript, Chart.js, Three.js |
| Backend | Python 3.10+, FastAPI, Uvicorn |

---

## 📝 Notes

- The backend serves **simulated sensor data** with realistic random variation.
- If the backend is **offline**, the frontend automatically falls back to local simulation so the dashboard still works.
- To connect real sensors, replace the simulation logic in `main.py` with actual hardware/SCADA reads.
