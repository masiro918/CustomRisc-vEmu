.section .text
.globl _start

_start:
    la a0, mmu_region_start
    li a1, 0x200
    li a7, 33
    ecall

.org 0x1FFFF
mmu_region_start:
    li t0, 0xFFFF
    lb t1, 0(t0)
