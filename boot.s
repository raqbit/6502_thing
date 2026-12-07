.cpu "65c02"

* = $0000
	.fill $7000, $ff
* = $7000
.logical $f000

UART_BASE = $8000

; Receive buffer (read) - requires DLAB=0
UART_RECV_BUF = UART_BASE
; Transmit holding register (write) - requires DLAB=0
UART_TRANSMIT = UART_BASE

; Divisor latch LSB (read/write) - requires DLAB=1
UART_DIV_LATCH_LSB = UART_BASE

; Interrupt enable (read/write) - Requires DLAB=0
UART_INT_EN = UART_BASE + %001

; Divisor latch MSB (read/write) - requires DLAB=1
UART_DIV_LATCH_MSB = UART_BASE + %001

; Interrupt identifier (read)
UART_INT_IDEN = UART_BASE + %010

; FIFO control (write)
UART_FIFO_CTRL = UART_BASE + %010

; Line control (read/write)
UART_LINE_CTRL = UART_BASE + %011

; Modem control (read/write)
UART_MODEM_CTRL = UART_BASE + %100

; Line status
UART_LINE_STAT = UART_BASE + %101

; Modem status
UART_MODEM_STAT = UART_BASE + %110

; Scratch (read/write)
UART_SCRATCH = UART_BASE + %111

UART_FIFO_CTRL_EN = %00000001
UART_FIFO_CTRL_CLR_RECV = %00000010

UART_LINE_CTRL_8BIT = %00000011
UART_LINE_CTRL_DLAB = 1 << 7
UART_LINE_STAT_DR = %00000001

reset:
	sei
	cld

uart_init:
	lda #(UART_FIFO_CTRL_EN | UART_FIFO_CTRL_CLR_RECV)
	sta UART_FIFO_CTRL	; Enable FIFOs, clear receive FIFO
	lda #$00
	sta UART_MODEM_CTRL	; Disable flow control
	sta UART_INT_EN		; Disable all interrupts

	ldx #UART_LINE_CTRL_DLAB
	stx UART_LINE_CTRL	; Enable DLAB
	ldx #72
	stx UART_DIV_LATCH_LSB	; 11.059200 Mhz / (9600 baud * 16)
	sta UART_DIV_LATCH_MSB	; Clear MSB - depends on last lda being 0x00
	lda #UART_LINE_CTRL_8BIT
	sta UART_LINE_CTRL ; Disable DLAB, configure 8-bit words, 1 stop-bit

uart_poll:
	lda UART_LINE_STAT
	and #UART_LINE_STAT_DR
	beq uart_poll	; Continue polling if zero (=no new data)

uart_echo:
	lda UART_RECV_BUF	; Read data
	sta UART_TRANSMIT	; Echo data back
	jmp uart_poll	; Go back to polling for new data

	.fill $fffc - *, $ff
* = $fffc
	.word reset
	.word $ffff
.endlogical
