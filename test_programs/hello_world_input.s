
.section .rodata
prompt: .asciz "Anna syote: \n"

.text
.globl _start
_start:
    li a7, 4
    la a0, prompt
    ecall

    li a7, 5
    li a0, 0x100
    ecall

    li t0, 10              

loop:
    beqz t0, done

    li a0, 0x100
    li a7, 4               
    ecall

    addi t0, t0, -1
    j loop

done:
    li a7, 10
    ecall
