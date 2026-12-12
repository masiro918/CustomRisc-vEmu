
.section .data

http_request:
    .ascii "GET / HTTP/1.1\r\nHost: example.com\r\nConnection: close\r\n\r\n"
req_len = . - http_request

response_buffer:
    .space 4096

.section .text
.globl _start

_start:
    la    a0, http_request     # a0 = pyynnön osoite
    la    a1, response_buffer  # a1 = vastauksen puskuri
    li    a7, 40
    ecall

    # tulostetaan sisältö
    li a7, 4
    la a0, response_buffer
    ecall

    # ohjelman lopetus 
    li    a7, 10
    ecall
