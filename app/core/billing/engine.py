from app.core.telemetry.collector import TELEMETRY_STORE

def compute_cost():
    total = 0.0

    for node_id, t in TELEMETRY_STORE.items():
        cost = t["tokens"] * 0.00001
        total += cost

    return round(total, 6)