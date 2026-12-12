# Overview
- ISA: RV32I-style subset plus ecall, ebreak, and sret
- Memory: 2 MiB
- Program loading: binaries are loaded at memory address 0x10054
- Registers: 32 general-purpose registers (x0..x31, with ABI names such as a0, a7)

## Supported Instructions
- Arithmetic: add, sub, addi, and, andi
- Shifts: sll/slli, srl/srli, sra/srai
- Memory: lb/lbu/lh/lhu/lw, sb/sh/sw/sd
- Control flow: beq, bne, blt, bge, bltu, bgeu, jal, jalr, lui, auipc, nop
- Privilege and trap instructions: ecall, ebreak, sret
- Privileged Execution Model in the Emulator

**The execution model is as follows:**

1. S-mode starts first (the emulator's "host" side).
2. Execution can transition from S-mode to restricted U-mode execution (ecall_33):
 - MMU base and limit are configured
 - address translation is enabled
 - execution jumps to the U-mode entry point
3. An ecall from U-mode transfers control back to an S-mode handler (trap path).

In this emulator, “M-mode” is effectively implemented as a built-in Python hook layer (hook_ecall.py) that services system calls when the MMU is disabled.

## System Calls

### 1) Direct System Call Path (MMU Disabled)
 - a7 = system call number
 - executor.py invokes the Python function ecall_<number> from hook_ecall.py

### 2) Trap Path (MMU Enabled)
 - ecall is redirected to syscall_trap_addr (configured via ecall_34)
 - the execution context is saved
 - the trap handler is executed
 - sret restores the execution context and resumes U-mode execution

### Built-in System Calls
 - 4: print string
 - 5: read input string
 - 10: terminate program
 - 21: read file (fs/)
 - 22: write file (fs/)
 - 23: delete file (fs/)
 - 33: enable MMU (base + limit + jump)
 - 34: set the system call trap-handler address
 - 40: HTTP GET (requests)

## Memory Protection

When enabled, the MMU performs base/limit checking:

 - allowed range: [base, base + limit]
 - on violation: MMU Exception → the emulator prints Memory access violation
