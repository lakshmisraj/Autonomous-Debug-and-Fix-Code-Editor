from dataclasses import dataclass

@dataclass
class DebugState:
    test_output: str | None = None
    attempts: int = 0
    max_attempts: int = 3
    done: bool = False
    summary: str | None = None