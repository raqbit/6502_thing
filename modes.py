class Addr(int):
    """
    Absolute addressing.
    """

    def __new__(cls, value: int):
        # -1 is used for un-resolved addresses
        assert -1 <= value <= 0xFFFF, "value out of range"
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


__all__ = ["Addr", "Val"]
