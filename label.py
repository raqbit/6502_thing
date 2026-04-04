from modes import Addr


class Label(Addr):
    def __new__(cls, name: str):
        # TODO: Stop inheriting from address, and create combined "addr" union type alias
        #   that can be used to take both a "resolved" address as well as a label
        return super().__new__(cls, -1)

    def __init__(self, name: str):
        self.name = name

    def __repr__(self) -> str:
        return f"[{self.name}]"

    def __hash__(self) -> int:
        return hash(id(self))
