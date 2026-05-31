"""
EHV Substation Digital Twin — FastAPI Backend
SIH 2025 | Simulated Live Sensor Data
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import random
import math
import time
from datetime import datetime
from predict import predict_fault

app = FastAPI(
    title="EHV Substation Digital Twin API",
    description="Live simulated sensor data for EHV Substation Dashboard",
    version="1.0.0"
)

# Allow frontend (HTML file) to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─── Helpers ───────────────────────────────────────────
def rnd(base: float, spread: float, decimals: int = 1) -> float:
    return round(base + (random.random() - 0.5) * spread, decimals)

def rnd_int(base: int, spread: int) -> int:
    return round(base + (random.random() - 0.5) * spread)

def hour_profile(hour: int) -> float:
    """Simulate realistic load profile over 24 hours."""
    return 0.5 + 0.4 * math.sin((hour - 6) * math.pi / 12)


# ─── Routes ────────────────────────────────────────────

@app.get("/")
def root():
    return {"message": "EHV Substation Digital Twin API is running ✅", "version": "1.0.0"}


@app.get("/api/telemetry")
def get_telemetry():
    """
    Live telemetry — called every 2 seconds by the frontend.
    Returns voltage, load, frequency, temperature, sync lag.
    """
    v400  = rnd(399.8, 0.5)
    v220  = rnd(219.4, 0.5)
    freq  = rnd(50.02, 0.04, 2)
    load  = rnd_int(842, 20)
    temp  = rnd(68.0, 1.5)
    lag   = rnd_int(12, 5)
    ict2_temp = rnd(54.0, 1.2)
    scada_current = rnd_int(487, 15)

    return {
        "timestamp": datetime.now().isoformat(),
        "voltage_400kv": v400,
        "voltage_220kv": v220,
        "frequency_hz": freq,
        "load_mw": load,
        "temp_ict1_c": temp,
        "temp_ict2_c": ict2_temp,
        "sync_lag_ms": lag,
        "scada_current_a": scada_current,
    }


@app.get("/api/circuit-breakers")
def get_circuit_breakers():
    """
    Returns current state of all circuit breakers.
    CB-7 is always in TRIP state (fault scenario).
    """
    breakers = [
        {"id": "CB-1",  "bay": "400kV Bay 1", "type": "SF6", "status": "Closed", "voltage": "400 kV", "current": f"{rnd_int(280,10)} A", "trip_time": "—", "health": rnd_int(97,2)},
        {"id": "CB-2",  "bay": "400kV Bay 2", "type": "SF6", "status": "Closed", "voltage": "400 kV", "current": f"{rnd_int(275,10)} A", "trip_time": "—", "health": rnd_int(96,2)},
        {"id": "CB-3",  "bay": "400kV Bay 3", "type": "SF6", "status": "Closed", "voltage": "400 kV", "current": f"{rnd_int(282,10)} A", "trip_time": "—", "health": rnd_int(95,2)},
        {"id": "CB-4",  "bay": "400kV Bay 4", "type": "SF6", "status": "Closed", "voltage": "400 kV", "current": f"{rnd_int(268,10)} A", "trip_time": "—", "health": rnd_int(94,2)},
        {"id": "CB-5",  "bay": "400kV Bay 5", "type": "SF6", "status": "Closed", "voltage": "400 kV", "current": f"{rnd_int(271,10)} A", "trip_time": "—", "health": rnd_int(96,2)},
        {"id": "CB-6",  "bay": "400kV Bay 6", "type": "SF6", "status": "Closed", "voltage": "400 kV", "current": f"{rnd_int(265,10)} A", "trip_time": "—", "health": rnd_int(93,2)},
        {"id": "CB-7 (Feeder-3)", "bay": "400kV Bay 7", "type": "SF6", "status": "TRIP",   "voltage": "400 kV", "current": "0 A",           "trip_time": "14:32:07", "health": 24},
        {"id": "CB-8",  "bay": "400kV Bay 8", "type": "SF6", "status": "Closed", "voltage": "400 kV", "current": f"{rnd_int(279,10)} A", "trip_time": "—", "health": rnd_int(91,2)},
        {"id": "CB-9",  "bay": "220kV Bay 1", "type": "SF6", "status": "Closed", "voltage": "220 kV", "current": f"{rnd_int(380,10)} A", "trip_time": "—", "health": rnd_int(88,2)},
        {"id": "CB-10", "bay": "220kV Bay 2", "type": "SF6", "status": "Closed", "voltage": "220 kV", "current": f"{rnd_int(375,10)} A", "trip_time": "—", "health": rnd_int(90,2)},
        {"id": "CB-11", "bay": "220kV Tie",   "type": "SF6", "status": "Closed", "voltage": "220 kV", "current": f"{rnd_int(210,10)} A", "trip_time": "—", "health": rnd_int(92,2)},
        {"id": "CB-12", "bay": "220kV Bay 3", "type": "SF6", "status": "Closed", "voltage": "220 kV", "current": f"{rnd_int(390,10)} A", "trip_time": "—", "health": rnd_int(89,2)},
    ]
    return {"breakers": breakers, "timestamp": datetime.now().isoformat()}


@app.get("/api/equipment-health")
def get_equipment_health():
    """Health index (0–100) for major equipment."""
    return {
        "timestamp": datetime.now().isoformat(),
        "equipment": [
            {"name": "ICT-1",       "health": rnd_int(73, 3),  "status": "warn"},
            {"name": "ICT-2",       "health": rnd_int(91, 2),  "status": "ok"},
            {"name": "CB-7",        "health": 24,              "status": "fault"},
            {"name": "400kV Bus A", "health": rnd_int(96, 1),  "status": "ok"},
            {"name": "SR-1 Reactor","health": rnd_int(67, 3),  "status": "warn"},
            {"name": "220kV Bus C", "health": rnd_int(88, 2),  "status": "ok"},
        ]
    }


@app.get("/api/alarms")
def get_alarms():
    """Returns current active alarms and events."""
    return {
        "active_count": 3,
        "timestamp": datetime.now().isoformat(),
        "alarms": [
            {"severity": "critical", "message": "CB-7 trip on Feeder-3. Isolation active.", "time": "14:32:07"},
            {"severity": "warning",  "message": f"ICT-1 oil temp {rnd(68,1.5)}°C — threshold 70°C", "time": "14:31:44"},
            {"severity": "warning",  "message": "SR-1 partial discharge rising",             "time": "14:29:12"},
            {"severity": "info",     "message": "AI model retrained — 97.3% accuracy",       "time": "13:00:00"},
            {"severity": "info",     "message": f"Digital twin sync verified — {rnd_int(12,5)}ms", "time": "12:45:30"},
        ]
    }


@app.get("/api/power-flow")
def get_power_flow():
    """Power flow data for buses and feeders."""
    return {
        "timestamp": datetime.now().isoformat(),
        "buses": [
            {"name": "400kV Bus A", "mw": rnd_int(842, 15), "mvar": rnd_int(214, 8),  "voltage_kv": rnd(399.8, 0.3)},
            {"name": "400kV Bus B", "mw": rnd_int(780, 15), "mvar": rnd_int(190, 8),  "voltage_kv": rnd(399.5, 0.3)},
            {"name": "ICT-1",       "mw": rnd_int(487, 10), "mvar": rnd_int(130, 5),  "voltage_kv": rnd(399.6, 0.2)},
            {"name": "ICT-2",       "mw": rnd_int(385, 10), "mvar": rnd_int(100, 5),  "voltage_kv": rnd(399.5, 0.2)},
            {"name": "220kV Bus C", "mw": rnd_int(390, 10), "mvar": rnd_int(95, 5),   "voltage_kv": rnd(219.4, 0.3)},
            {"name": "220kV Bus D", "mw": rnd_int(350, 10), "mvar": rnd_int(80, 5),   "voltage_kv": rnd(218.9, 0.3)},
            {"name": "FDR-1",       "mw": rnd_int(120, 8),  "mvar": rnd_int(32, 3),   "voltage_kv": rnd(219.2, 0.2)},
            {"name": "FDR-2",       "mw": rnd_int(145, 8),  "mvar": rnd_int(42, 3),   "voltage_kv": rnd(219.0, 0.2)},
            {"name": "FDR-4",       "mw": rnd_int(125, 8),  "mvar": rnd_int(38, 3),   "voltage_kv": rnd(219.1, 0.2)},
        ],
        "losses": {
            "copper_loss_mw": rnd(8.2, 0.3),
            "iron_loss_mw":   rnd(3.1, 0.2),
            "other_mw":       rnd(1.4, 0.1),
        }
    }


@app.get("/api/environment")
def get_environment():
    """Environmental sensor readings."""
    hour = datetime.now().hour
    base_temp = 28 + 10 * math.sin((hour - 6) * math.pi / 12)
    return {
        "timestamp": datetime.now().isoformat(),
        "ambient_temp_c":   rnd(base_temp, 1.5),
        "humidity_pct":     rnd(65, 5),
        "wind_speed_kmh":   rnd(12, 4),
        "rainfall_mm":      rnd(0, 0.5) if hour < 18 else rnd(2, 1),
        "solar_irradiance": rnd(600, 50) if 6 <= hour <= 18 else 0.0,
        "air_quality_index": rnd_int(72, 10),
    }


@app.get("/api/load-profile")
def get_load_profile():
    """24-hour historical load profile."""
    load_data = [420,380,360,340,330,350,480,620,750,820,860,880,870,842,830,850,900,940,920,880,820,750,620,480]
    noise = [rnd_int(0, 15) for _ in range(24)]
    return {
        "labels": [f"{i}:00" for i in range(24)],
        "load_mw": [load_data[i] + noise[i] for i in range(24)],
        "voltage_kv": [round(399 + random.random() * 1.8 - 0.4, 2) for _ in range(24)],
        "reactive_mvar": [round(180 + math.sin(i / 3) * 30 + random.random() * 10, 1) for i in range(24)],
    }


@app.get("/api/system-health-index")
def get_system_health_index():
    """Radar chart data for overall system health."""
    return {
        "timestamp": datetime.now().isoformat(),
        "labels": ["Efficiency","Reliability","Safety","Performance","Availability","Sustainability"],
        "values": [
            rnd_int(88, 3),
            rnd_int(91, 2),
            rnd_int(85, 3),
            rnd_int(79, 4),
            rnd_int(93, 2),
            rnd_int(82, 3),
        ]
    }


@app.get("/api/overview")
def get_overview():
    """Top-level KPI summary cards."""
    return {
        "timestamp": datetime.now().isoformat(),
        "total_load_mw":     rnd_int(842, 20),
        "system_voltage_kv": rnd(399.8, 0.3),
        "active_alarms":     3,
        "uptime_pct":        rnd(99.97, 0.02, 2),
    }


@app.get("/predict")
def get_prediction(voltage: float, frequency: float, temperature: float, load: float):
    result = predict_fault(voltage, frequency, temperature, load)
    return {
        "status": result,
        "message": "AI prediction successful"
    }
