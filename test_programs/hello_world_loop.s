
.section .rodata
msg: .asciz "hello world\n"

.text
.globl _start
_start:
    li t0, 10          

loop:
    beqz t0, done      

    li a7, 4           
    la a0, msg         
    ecall

    addi t0, t0, -1    
    j loop

done:
    li a7, 10          
    ecall
