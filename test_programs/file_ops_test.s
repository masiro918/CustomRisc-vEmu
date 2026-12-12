.text
.globl _start
_start:
    # Kirjoitetaan tiedosto
    li a7, 22
    la a0, file_name
    la a1, file_content
    ecall

    # Luetaan sen sisältö
    li a1, 0x100000   # lukuosoite
    li a7, 21
    la a0, file_name
    ecall

    # Tulostetaan
    li a7, 4
    mv a0, a1
    ecall

    # Poistetaan tiedosto
    li a7, 23
    la a0, file_name
    ecall

    # Lopputulostus
    li a7, 4
    la a0, msg_done
    ecall

    li a7, 10
    ecall

.section .rodata

file_name:      .asciz "full_feature_test.txt"
file_content:   .asciz "Hello world!\n"
msg_done:       .asciz "The file was removed!\n"
