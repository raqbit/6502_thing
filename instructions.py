import abc
from dataclasses import dataclass
from typing import overload

from modes import Addr, Val


@dataclass(init=False, repr=False)
class Instruction[ModeT: (Val, Addr, Val | Addr) = Addr | Val](abc.ABC):
    __slots__ = ("mode",)
    mode: ModeT

    @overload
    def __init__(self, *, val: int):
        ...

    @overload
    def __init__(self, *, from_: Addr):
        ...

    @overload
    def __init__(self, *, to: Addr):
        ...

    def __init__(
        self,
            *,
            val: int | None = None,
            from_: Addr | None = None,
            to: Addr | None = None,
    ):
        if val is not None:
            self.mode = Val(val)
        elif from_ is not None:
            self.mode = from_
        elif to is not None:
            self.mode = to

    @property
    @abc.abstractmethod
    def opcode(self) -> int:
        """
        The opcode to use for the instruction.
        """
        ...

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}({self.mode})"

class ImpliedInst(int):
    def __new__(cls, name: str, op: int):
        return super().__new__(cls, op)

    def __init__(self, name: str, op: int):
        self.name = name

    def __repr__(self) -> str:
        return self.name

IncY = ImpliedInst("IncY", 0xc8)
"""
Increment Y register.
"""

NoOp = ImpliedInst("Nop", 0xea)
"""
Increment Y register.
"""

class LoadA(Instruction[Val | Addr]):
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


class LoadY(Instruction[Val | Addr]):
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


class StoreA(Instruction[Addr]):
    """
    Store contents of accumulator into memory.
    """

    @property
    def opcode(self) -> int:
        match self.mode:
            case Addr():
                return 0x8D


class StoreY(Instruction[Addr]):
    """
    Store contents of Y register into memory.
    """

    @property
    def opcode(self) -> int:
        match self.mode:
            case Addr():
                return 0x8C


class Jmp(Instruction[Addr]):
    """
    Jump to new location.
    """

    @property
    def opcode(self) -> int:
        match self.mode:
            case Addr():
                return 0x4C


__all__ = ["IncY", "Instruction", "ImpliedInst", "LoadA", "LoadY", "NoOp", "StoreA", "StoreY", "Jmp"]
