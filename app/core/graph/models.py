from dataclasses import dataclass, field
from typing import List, Dict, Any

@dataclass
class Node:
    id: str
    type: str
    data: Dict[str, Any] = field(default_factory=dict)
    dependencies: List[str] = field(default_factory=list)

@dataclass
class ExecutionGraph:
    nodes: Dict[str, Node] = field(default_factory=dict)