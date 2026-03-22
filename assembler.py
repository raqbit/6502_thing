from collections.abc import Iterable

from instructions import ImpliedInst, Instruction
from label import Label
from modes import Addr, Val


def _assemble_mode(mode: Addr | Val) -> Iterable[int]:
    match mode:
        case Val():
            yield mode & 0xFF
        case Addr():
            yield mode & 0xFF
            yield mode >> 8


type AnyInst = Instruction | ImpliedInst


def assemble(elem: list[AnyInst | Label], start: int = 0x0000) -> bytearray:
    result = bytearray()

    labels = {}
    offset = start

    # TODO: labels can now not be used to jump forward
    for elm in elem:
        start_len = len(result)
        match elm:
            case Label() as lbl:
                labels[lbl] = offset
            case int() as inst:
                result.append(inst)
            case Instruction(opcode=opcode, mode=Label() as lbl):
                result.append(opcode)
                assert lbl in labels, "label not found"
                result.extend(_assemble_mode(mode=Addr(labels[lbl])))
            case Instruction(opcode=opcode, mode=Val() | Addr() as mode):
                result.append(opcode)
                result.extend(_assemble_mode(mode))
        offset += len(result) - start_len

    return result
