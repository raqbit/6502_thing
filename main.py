from typing import Final, reveal_type

from assembler import assemble
from instructions import (
    Jump,
    LoadA,
    StoreA,
    And, BranchNotZero,
)
from label import Label
from modes import Addr, Val
from rom import Rom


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

    INT_EN: Final = _base + 0b001
    """
    Interrupt enable (read/write)
    
    Requires DLAB=0
    """

    DIV_LATCH_HI: Final = _base + 0b001
    """
    Divisor latch MSB (read/write)

    Requires DLAB=1
    """

    INT_IDEN: Final = _base + 0b010
    """
    Interrupt identifier (read)
    """

    FIFO_CTRL: Final = _base + 0b010
    """
    FIFO control (write)
    """

    LINE_CTRL: Final = _base + 0b011
    """
    Line control (read/write)
    """

    MODEM_CTRL: Final = _base + 0b100
    """
    Modem control (read/write)
    """

    LINE_STAT: Final = _base + 0b101
    """
    Line status
    """

    MODEM_STAT: Final = _base + 0b110
    """
    Modem status
    """

    SCRATCH: Final = _base + 0b111
    """
    Scratch (read/write)
    """


LINE_CTRL_8BIT = 0b00000011
LINE_CTRL_DLAB = 1 << 7

LINE_STAT_DR = 0b00000001

LBL_LOOP = Label("LOOP")
LBL_PUT = Label("PUT")


def main():
    rom_start = Addr(0xF000)
    rom_size = 0x1000

    init_vec = Addr(0xFFFC)

    # Poll LSR, bit 0 indicates data ready, cleared by reading receive buffer

    code = [
        LoadA(Val(0)),
        StoreA(to=Uart.MODEM_CTRL),  # Disable flow control
        StoreA(to=Uart.FIFO_CTRL),  # Disable FIFOs
        LoadA(Val(LINE_CTRL_DLAB)),  # enable DLAB
        StoreA(to=Uart.LINE_CTRL),
        LoadA(Val(72)),  # 11.059200 Mhz / (9600 baud * 16)
        StoreA(to=Uart.DIV_LATCH_LO),
        LoadA(Val(0x00)),
        StoreA(to=Uart.DIV_LATCH_HI),
        LoadA(Val(LINE_CTRL_8BIT)),  # 8-bit words, no stop-bits, disable DLAB
        StoreA(to=Uart.LINE_CTRL),
        LBL_LOOP,
        LoadA(Uart.LINE_STAT),
        And(Val(LINE_STAT_DR)),
        # BranchNotZero(rel=),
        Jump(LBL_LOOP),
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
