
boot.bin: boot.s
	64tass -Wall -B -C -a -b -i boot.s -o boot.bin

