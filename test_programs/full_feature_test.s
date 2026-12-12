

.section .rodata
msg_start:      .asciz "FULL TEST START\n"
msg_arith:      .asciz "ARITH_OK\n"
msg_shift:      .asciz "SHIFT_OK\n"
msg_mem:        .asciz "MEM_OK\n"
msg_branch:     .asciz "BRANCH_OK\n"
msg_call:       .asciz "CALL_OK\n"
msg_done:       .asciz "FULL TEST DONE\n"
msg_fail:       .asciz "FAIL\n"

file_name:      .asciz "full_feature_test.txt"
file_content:   .asciz "IO_OK\n"

.text
.globl _start
_start:
    # Alkutulostus
    li a7, 4
    la a0, msg_start
    ecall

    # --------------------------------------------------
    # 1) Aritmetiikka + silmukka: sum(1..10) = 55
    # --------------------------------------------------
    li t0, 1          # i
    li t1, 0          # sum
    li t2, 11         # raja (i < 11)

sum_loop:
    add t1, t1, t0
    addi t0, t0, 1
    blt t0, t2, sum_loop

    li t3, 55
    bne t1, t3, fail

    li a7, 4
    la a0, msg_arith
    ecall

    # --------------------------------------------------
    # 2) Shiftit (signed/unsigned)
    # --------------------------------------------------
    li t0, -8
    srai t1, t0, 1    # -4
    li t2, -4
    bne t1, t2, fail

    li t0, 8
    srli t1, t0, 1    # 4
    li t2, 4
    bne t1, t2, fail

    li a7, 4
    la a0, msg_shift
    ecall

    # --------------------------------------------------
    # 3) Branchit signed/unsigned
    # --------------------------------------------------
    li t0, -1
    li t1, 1

    blt t0, t1, signed_ok
    j fail

signed_ok:
    # unsigned: 0xFFFFFFFF < 1 on epätosi -> branch EI saa toteutua
    bltu t0, t1, fail

    li a7, 4
    la a0, msg_branch
    ecall

    # --------------------------------------------------
    # 4) Funktiokutsu (jal + ret)
    # --------------------------------------------------
    jal ra, test_call
    li t1, 99
    bne t0, t1, fail

    li a7, 4
    la a0, msg_call
    ecall

    # --------------------------------------------------
    # 5) Tiedosto-I/O: ecall_22 kirjoitus + ecall_21 luku + tulostus
    # --------------------------------------------------
    li a7, 22
    la a0, file_name
    la a1, file_content
    ecall

    li t0, 0x100000   # lukuosoite
    li a7, 21
    la a0, file_name
    mv a1, t0
    ecall

    li a7, 4
    mv a0, t0
    ecall

    # Lopputulostus
    li a7, 4
    la a0, msg_done
    ecall

    li a7, 10
    ecall

# Palauttaa t0 = 99
test_call:
    li t0, 99
    ret

fail:
    li a7, 4
    la a0, msg_fail
    ecall

    li a7, 10
    ecall
