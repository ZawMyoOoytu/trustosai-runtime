from fastapi import APIRouter
from pydantic import BaseModel
import time

from app.core.graph.builder import build_graph
from app.core.policy.transformer import transform_graph
from app.core.graph.executor import execute_graph
from app.core.billing.engine import compute_cost

router = APIRouter()


# ✅ REQUEST MODEL (IMPORTANT FIX)
class RunRequest(BaseModel):
    task: str


@router.post("/api/run-agent")
def run_agent(payload: RunRequest):

    start = time.time()

    # ✅ FIXED ACCESS
    task = payload.task

    # 1. BUILD GRAPH
    graph = build_graph(task)

    # 2. POLICY TRANSFORM
    graph = transform_graph(graph, task)

    # 3. EXECUTE
    result = execute_graph(graph)

    # 4. BILLING
    cost = compute_cost()

    return {
        "success": True,
        "data": {
            "graph": result,
            "cost": cost,
            "latency_ms": round((time.time() - start) * 1000)
        }
    }