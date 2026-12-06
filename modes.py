
# noinspection bad-return
class Addr(int):
    """
    Absolute addressing.
    """

    def __new__(cls, value: int):
        # -1 is used for un-resolved addresses
        assert -1 <= value <= 0xFFFF, "value out of range"
        return super().__new__(cls, value)

    def __add__(self, other: int) -> Addr:
        return Addr(self + other)

    def __sub__(self, other: int) -> Addr:
        return Addr(self - other)

    def __and__(self, other: int) -> Addr:
        return Addr(self & other)

    def __or__(self, other: int) -> Addr:
        return Addr(self | other)

    def __xor__(self, other: int) -> Addr:
        return Addr(self ^ other)

    def __repr__(self) -> str:
        return f"${self:04x}"

class Rel(int):
    """
    Relative addressing.
    """

    def __new__(cls, value: int):
        assert -128 <= value <= 127, "value out of range"
        return super().__new__(cls, value)

    def __repr__(self) -> str:
        return f"${self:04x}"


class Val(int):
    """
    Use immediate value.
    """

    def __new__(cls, value: int):
        assert 0 <= value <= 255, "value out of range"
        return super().__new__(cls, value)

    def __repr__(self) -> str:
        return f"#{self:02x}"

type AnyMode = Addr | Rel | Val

__all__ = ["AnyMode", "Addr", "Rel", "Val"]
