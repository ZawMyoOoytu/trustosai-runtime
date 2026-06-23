TELEMETRY_STORE = {}

def record_telemetry(node_id, node_type, output):
    TELEMETRY_STORE[node_id] = {
        "node_type": node_type,
        "output": output,
        "tokens": len(output) * 2,
        "latency": 10
    }