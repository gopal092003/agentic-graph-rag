# packages/core/agents/budget.py

from typing import Optional


class BudgetManager:
    """
    Controls execution limits (steps and tokens).
    """

    def __init__(
        self,
        max_steps: int = 5,
        max_tokens: int = 4096,
    ) -> None:
        self.max_steps = max_steps
        self.max_tokens = max_tokens

        self._steps_used = 0
        self._tokens_used = 0

    def can_continue(self) -> bool:
        return self._steps_used < self.max_steps

    def consume_step(self) -> None:
        self._steps_used += 1

    def add_tokens(self, tokens: int) -> None:
        self._tokens_used += tokens

    def remaining_steps(self) -> int:
        return max(0, self.max_steps - self._steps_used)

    def remaining_tokens(self) -> int:
        return max(0, self.max_tokens - self._tokens_used)

    def reset(self) -> None:
        self._steps_used = 0
        self._tokens_used = 0


# Singleton
budget_manager = BudgetManager()