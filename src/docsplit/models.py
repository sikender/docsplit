from dataclasses import dataclass, asdict
from typing import Dict, Any


@dataclass
class Chunk:
    text: str
    index: int
    metadata: Dict[str, Any]

    def to_dict(self):
        return asdict(self)
