
.section .rodata
msg: .asciz "hello world from parent\n"
file_name: .asciz "hello_world_once.out"

.text
.globl _start
_start:
    li t0, 0x100000         # destination

    li a7, 4           
    la a0, msg         
    ecall

    li a7, 21
    la a0, file_name
    mv a1, t0
    ecall

    jr t0
