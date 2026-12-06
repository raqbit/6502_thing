import dataclasses
from modes import Addr


class Label:
    name: str
    def __init__(self, name: str):
        self.name = name

    def __repr__(self) -> str:
        return f"[{self.name}]"

    def __hash__(self) -> int:
        return hash(id(self))
