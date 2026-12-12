
.section .rodata
msg: .asciz "hello world from child\n"

.text
.globl _start
_start:       
    li a7, 4           
    la a0, msg         
    ecall

done:
    li a7, 10          
    ecall
