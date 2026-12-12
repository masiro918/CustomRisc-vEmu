from registers import RegisterFile
from memory import Memory
from pc import ProgramCounter

import os
import requests

PREFIX = "fs/"

def ecall_4(pc: ProgramCounter, registers: RegisterFile, memory: Memory):
    addr_str = registers.read_register(10)

    while True:
        char = memory.load_byte(addr_str)
        if char == 0:
            break
        print(chr(char), end='')

        addr_str += 1

def ecall_5(pc: ProgramCounter, registers: RegisterFile, memory: Memory):
    addr_dst = registers.read_register(10)

    _str = input() + "\n"
    memory.store_bytes(addr_dst, bytes(_str, "utf-8"))

def ecall_10(pc: ProgramCounter, registers: RegisterFile, memory: Memory):
    raise Exception("exit")

def ecall_21(pc: ProgramCounter, registers: RegisterFile, memory: Memory):
    addr_file_name = registers.read_register(10)
    dst_addr = registers.read_register(11)

    file_name = ""
    while True:
        char = memory.load_byte(addr_file_name)
        if char == 0:
            break
        file_name += chr(char)
        addr_file_name += 1

    f=open( PREFIX + file_name, "rb")
    content = f.read()
    f.close()

    memory.store_bytes(dst_addr, content)

def ecall_22(pc: ProgramCounter, registers: RegisterFile, memory: Memory):
    addr_file_name = registers.read_register(10)
    src_addr = registers.read_register(11)

    file_name = ""
    while True:
        char = memory.load_byte(addr_file_name)
        if char == 0:
            break
        file_name += chr(char)
        addr_file_name += 1

    content = bytearray()
    while True:
        char = memory.load_byte(src_addr)
        if char == 0:
            break
        content.append(char)
        src_addr += 1

    f=open( PREFIX + file_name, "wb")
    f.write(content)
    f.close()

def ecall_23(pc: ProgramCounter, registers: RegisterFile, memory: Memory):
    addr_file_name = registers.read_register(10)

    file_name = ""
    while True:
        char = memory.load_byte(addr_file_name)
        if char == 0:
            break
        file_name += chr(char)
        addr_file_name += 1

    file_name =  PREFIX + file_name
    os.remove(file_name)

def ecall_33(pc: ProgramCounter, registers: RegisterFile, memory: Memory):
    # a0: base, a1: limit
    # when set, goto base and start execution. 
    # MMU disabled when ecall is called first time
    base = registers.read_register(10)
    limit = registers.read_register(11)

    memory._mmu.set_base(base)
    memory._mmu.set_limit(limit)
    memory._mmu.enable_translation()
    pc.set(base)

def ecall_34(pc: ProgramCounter, registers: RegisterFile, memory: Memory):
    trap_addr = registers.read_register(10)
    memory._mmu._syscall_trap_addr = trap_addr

def ecall_35(pc: ProgramCounter, registers: RegisterFile, memory: Memory):
    return

def ecall_40(pc: ProgramCounter, registers: RegisterFile, memory: Memory):
    # http socket
    request_addr = registers.read_register(10)
    response_addr = registers.read_register(11)

    request = ""
    while True:
        char = memory.load_byte(request_addr)
        if char == 0:
            break
        request += chr(char)
        request_addr += 1

    method = request.split(" ")[0]
    dst_host = request.split("Host: ")[1].split("\r\n")[0]
    params = request.split(" ")[1]

    if "https://" not in dst_host:
        dst_host = "https://" + dst_host

    if method == "GET":
        response = requests.get(dst_host, params)
        memory.store_bytes(response_addr, bytes(str(response.text).encode("utf-8")))
        return

    memory.store_bytes(response_addr, bytes(str("Unsupported method").encode("utf-8")))

