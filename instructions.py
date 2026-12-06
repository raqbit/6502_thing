import abc
from dataclasses import dataclass
from typing import assert_never, cast, overload

from modes import Addr, Rel, Val


@dataclass(frozen=True, slots=True, repr=False)
class Instruction[ModeT: (Val, Addr, Rel)](abc.ABC):
    mode: ModeT

    @property
    @abc.abstractmethod
    def opcode(self) -> int:
        """
        The opcode to use for the instruction.
        """

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}({self.mode})"


class ImpliedInst(int):
    def __new__(cls, name: str, op: int):
        return super().__new__(cls, op)

    def __init__(self, name: str, op: int):
        self.name = name

    def __repr__(self) -> str:
        return self.name


IncY = ImpliedInst("IncY", 0xC8)
"""
Increment Y register.
"""

YtoA = ImpliedInst("YtoA", 0x98)
"""
Transfer value in Y register to accumulator.
"""

NoOp = ImpliedInst("NoOp", 0xEA)
"""
Increment Y register.
"""

ReturnFromSub = ImpliedInst("ReturnFromSub", 0x60)
"""
Return from subroutine.
"""

PushA = ImpliedInst("PushA", 0x48)
"""
Push accumulator onto stack.
"""

PopA = ImpliedInst("PopA", 0x68)
"""
Pop accumulator from stack.
"""

PushY = ImpliedInst("PushY", 0x5A)
"""
Push Y register onto stack.
"""

PopY = ImpliedInst("PopY", 0x7A)
"""
Pop Y register from stack.
"""


class LoadA[ModeT: (Val, Addr)](Instruction[ModeT]):
    """
    Load value into the accumulator.
    """
    @property
    def opcode(self) -> int:
        match self.mode:
            case Val():
                return 0xA9
            case Addr():
                return 0xAD
            case _:
                assert_never(self.mode)


class LoadY[ModeT: (Val, Addr)](Instruction[ModeT]):
    """
    Load value into the Y register.
    """

    @property
    def opcode(self) -> int:
        match self.mode:
            case Val():
                return 0xA0
            case Addr():
                return 0xAC
            case _:
                assert_never(self.mode)


class StoreA(Instruction[Addr]):
    """
    Store contents of accumulator into memory.
    """

    def __init__(self, *, to: Addr) -> None:
        super().__init__(mode=to)

    @property
    def opcode(self) -> int:
        match self.mode:
            case Addr():
                return 0x8D


class StoreY(Instruction[Addr]):
    """
    Store contents of Y register into memory.
    """

    def __init__(self, *, to: Addr) -> None:
        super().__init__(mode=to)

    @property
    def opcode(self) -> int:
        match self.mode:
            case Addr():
                return 0x8C


class And(Instruction[Val]):
    """
    AND value with accumulator.
    """

    def __init__(self, with_: int) -> None:
        super().__init__(mode=Val(with_))

    @property
    def opcode(self) -> int:
        match self.mode:
            case Val():
                return 0x29


class BranchNotZero(Instruction[Rel]):
    @property
    def opcode(self) -> int:
        match self.mode:
            case Rel():
                return 0xD0


class Jump(Instruction[Addr]):
    """
    Jump to new location.
    """

    @property
    def opcode(self) -> int:
        match self.mode:
            case Addr():
                return 0x4C


class JumpToSub(Instruction[Addr]):
    """
    Jump to subroutine.
    """

    def __init__(self, sr: Addr):
        super().__init__(mode=sr)

    @property
    def opcode(self) -> int:
        match self.mode:
            case Addr():
                return 0x20


__all__ = [
    "And",
    "BranchNotZero",
    "ImpliedInst",
    "IncY",
    "Instruction",
    "Jump",
    "JumpToSub",
    "LoadA",
    "LoadY",
    "NoOp",
    "ReturnFromSub",
    "StoreA",
    "StoreY",
    "YtoA",
]
