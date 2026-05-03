# packages/core/agents/memory.py

from typing import List, Dict, Any


class AgentMemory:
    """
    Simple in-memory store for agent reasoning steps.
    """

    def __init__(self, max_items: int = 20) -> None:
        self.max_items = max_items
        self._memory: List[Dict[str, Any]] = []

    def add(self, item: Dict[str, Any]) -> None:
        self._memory.append(item)
        if len(self._memory) > self.max_items:
            self._memory.pop(0)

    def get_all(self) -> List[Dict[str, Any]]:
        return self._memory

    def clear(self) -> None:
        self._memory = []


# Singleton
agent_memory = AgentMemory()