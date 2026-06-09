from dataclasses import dataclass
@dataclass(frozen=True)
class Decision:
    allowed: bool
    remaining: int
    retry_after_ms: int