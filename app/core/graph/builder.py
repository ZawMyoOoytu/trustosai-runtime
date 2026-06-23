import uuid
from .models import ExecutionGraph, Node

def build_graph(task: str) -> ExecutionGraph:
    graph = ExecutionGraph()

    graph.nodes["n1"] = Node(
        id="n1",
        type="planner",
        data={"task": task},
        dependencies=[]
    )

    graph.nodes["n2"] = Node(
        id="n2",
        type="reasoner",
        data={},
        dependencies=["n1"]
    )

    graph.nodes["n3"] = Node(
        id="n3",
        type="critic",
        data={},
        dependencies=["n2"]
    )

    return graph