from modes import Addr


class Label(Addr):
    def __new__(cls, name: str):
        return super().__new__(cls, -1)

    def __init__(self, name: str):
        self.name = name

    def __repr__(self) -> str:
        return f'[{self.name}]'