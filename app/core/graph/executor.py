from app.core.telemetry.collector import record_telemetry

def execute_graph(graph):
    results = {}

    for node_id, node in graph.nodes.items():

        # simulate execution
        output = f"executed {node.type}"

        # telemetry embedded
        record_telemetry(node_id, node.type, output)

        results[node_id] = output

    return results