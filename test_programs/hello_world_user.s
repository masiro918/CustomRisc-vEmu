
.section .rodata
msg: .asciz "hello world from u-mode\n"

.text
.globl _start
_start:       
    li a7, 1           
    la a0, msg         
    ecall

done:
    ebreak
