
.section .rodata
file_name: .asciz "ecall_22_test.txt"
file_content: .asciz "ecall_22 toimii\n"

.text
.globl _start
_start:
    li a7, 22
    la a0, file_name
    la a1, file_content
    ecall

    li t0, 0x100000         # destination buffer for readback

    li a7, 21
    la a0, file_name
    mv a1, t0
    ecall

    li a7, 4
    mv a0, t0
    ecall

    li a7, 10
    ecall
