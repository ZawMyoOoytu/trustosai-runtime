from app.core.graph.models import ExecutionGraph, Node

def transform_graph(graph: ExecutionGraph, task: str) -> ExecutionGraph:
    """
    POLICY = GRAPH COMPILER LAYER (PATENT CORE)
    """

    # Example policy rule
    if "high-risk" in task.lower():
        graph.nodes["n3"].type = "strict_critic"

    # Inject additional node (transformation)
    graph.nodes["n1"].data["policy_applied"] = True

    return graph