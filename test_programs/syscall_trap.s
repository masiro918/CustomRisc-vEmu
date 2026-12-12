
.section .rodata
msg: .asciz "hello world from s-mode\n"
file_name: .asciz "hello_world_user.out"

.text
.globl _start
_start:
    la t0, mmu_region_start         # destination

    li a7, 4           
    la a0, msg         
    ecall

    li a7, 21
    la a0, file_name
    mv a1, t0
    ecall
    
    # setup syscall trap
    la a0, syscall_trap
    li a7, 34
    ecall
    
    # setup MMU
    la a0, mmu_region_start
    li a1, 0x200
    li a7, 33
    ecall

syscall_trap:
    li t0, 1
    beq a7, t0, print
    ebreak
print:
    li a7, 4
    ecall
    sret

.org 0x1FFFF
mmu_region_start:
    nop
