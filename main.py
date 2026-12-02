from assembler import assemble
from instructions import (
    IncY,
    Jump,
    LoadA,
    LoadY,
    StoreA,
    NoOp,
    JumpToSub,
    ReturnFromSub,
    YtoA,
    PushY,
    PopY,
    StoreY,
)
from label import Label
from modes import Addr
from rom import Rom
from typing import Final


class Uart:
    _base = Addr(0x8000)

    RECV_BUF: Final = _base
    """
    Receive buffer (read)
    
    Requires DLAB=0
    """

    TRANSMIT: Final = _base
    """
    Transmit holding register (write)
    
    Requires DLAB=0
    """

    DIV_LATCH_LO: Final = _base
    """
    Divisor latch LSB (read/write)

    Requires DLAB=1
    """

    INT_EN: Final = Addr(_base + 0b001)
    """
    Interrupt enable (read/write)
    
    Requires DLAB=0
    """

    DIV_LATCH_HI: Final = Addr(_base + 0b001)
    """
    Divisor latch MSB (read/write)

    Requires DLAB=1
    """

    INT_IDEN: Final = Addr(_base + 0b010)
    """
    Interrupt identifier (read)
    """

    FIFO_CTRL: Final = Addr(_base + 0b010)
    """
    FIFO control (write)
    """

    LINE_CTRL: Final = Addr(_base + 0b011)
    """
    Line control (read/write)
    """

    MODEM_CTRL: Final = Addr(_base + 0b100)
    """
    Modem control (read/write)
    """

    LINE_STAT: Final = Addr(_base + 0b101)
    """
    Line status
    """

    MODEM_STAT: Final = Addr(_base + 0b110)
    """
    Modem status
    """

    SCRATCH: Final = Addr(_base + 0b111)
    """
    Scratch (read/write)
    """


LINE_CTRL_8BIT = 0b00000011
LINE_CTRL_DLAB = 1 << 7

LBL_LOOP = Label("LOOP")
LBL_PUT = Label("PUT")


def main():
    rom_start = Addr(0xF000)
    rom_size = 0x1000

    init_vec = Addr(0xFFFC)

    code = [
        LoadA(val=0),
        StoreA(to=Uart.MODEM_CTRL),  # Disable flow control
        StoreA(to=Uart.FIFO_CTRL),  # Disable FIFOs
        LoadA(val=LINE_CTRL_DLAB),  # enable DLAB
        StoreA(to=Uart.LINE_CTRL),
        LoadA(val=72),  # 11.059200 Mhz / (9600 baud * 16)
        StoreA(to=Uart.DIV_LATCH_LO),
        LoadA(val=0x00),
        StoreA(to=Uart.DIV_LATCH_HI),
        LoadA(val=LINE_CTRL_8BIT),  # 8-bit words, no stop-bits, disable DLAB
        StoreA(to=Uart.LINE_CTRL),
        LBL_LOOP,
        LoadA(val=ord("H")),
        StoreA(to=Uart.TRANSMIT),
        LoadA(val=ord("E")),
        StoreA(to=Uart.TRANSMIT),
        LoadA(val=ord("L")),
        StoreA(to=Uart.TRANSMIT),
        LoadA(val=ord("L")),
        StoreA(to=Uart.TRANSMIT),
        LoadA(val=ord("O")),
        StoreA(to=Uart.TRANSMIT),
        LoadA(val=ord("\r")),
        StoreA(to=Uart.TRANSMIT),
        LoadA(val=ord("\n")),
        StoreA(to=Uart.TRANSMIT),
        Jump(to=LBL_LOOP),
        LBL_PUT,
    ]

    code_ass = assemble(code, start=rom_start)

    rom = Rom(size=rom_size, start=rom_start, init=code_ass)

    # Write init vector
    rom[init_vec] = rom_start

    with open("rom.bin", "wb") as f:
        f.write(bytearray([0xEA] * (0x8000 - rom_size)))
        f.write(rom)


if __name__ == "__main__":
    main()
