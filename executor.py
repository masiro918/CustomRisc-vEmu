from decoder import Instruction
from registers import RegisterFile
from memory import Memory
from pc import ProgramCounter
from mmu import MMU
from misc import *

class InstructionExecutor:
    def __init__(self, register_file: RegisterFile, memory: Memory, program_counter: ProgramCounter):
        self.register_file = register_file
        self.memory = memory
        self.program_counter = program_counter

    def _write(self, rd, value):
        self.register_file.write_register(rd, u32(value))

    def execute(self, instruction: Instruction, debug=False) -> bool:
        op = instruction.opcode
        rf, mem, pc = self.register_file, self.memory, self.program_counter

        if debug: print(f"{hex(pc.pc)}:", op)

        import re

        from hook_ecall import (
            ecall_4, ecall_5, ecall_10, ecall_21, ecall_22, ecall_23, ecall_33, ecall_34,
            ecall_35, ecall_40
        )
        
        if op == "ebreak":
            ecall_10(pc, self.register_file, self.memory)
            return True

        if op == "ecall" and self.memory._mmu._enabled == False:
            sys_num = self.register_file.read_register(17)

            # Security check for injections
            if not re.match(r'[0-9]+', str(sys_num)):
                raise Exception("Illegal sys_num")

            pc.increment()
            exec(f"ecall_{str(sys_num)}(pc, self.register_file, self.memory)")

            return False

        if op == "ecall" and self.memory._mmu._enabled:
            trap_addr = self.memory._mmu._syscall_trap_addr
            old_pc = pc.pc + 4
            pc.set(trap_addr)
            self.memory._mmu._enabled = False
            self.memory._mmu.save_context(rf, ProgramCounter(old_pc))
            return False

        if op == "sret":
            rf, _pc = self.memory._mmu.restore_context()
            self.register_file = rf
            pc.set(_pc.pc)
            self.memory._mmu.enable_translation()
            return False
        
        if op == "nop":
            pc.increment()
            return False
        
        if op in ("lb", "lh", "lw", "lbu", "lhu"):
            sizes = {"lb": "b", "lh": "h", "lw": "w", "lbu": "bu", "lhu": "hu"}
            self._write(instruction.rd, mem.load(rf.read_register(instruction.rs1) + instruction.imm, sizes[op])) # type: ignore
            pc.increment()
            return False
        
        if op == "la":
            self._write(instruction.rd, rf.read_register(instruction.rs1) + instruction.imm) # type: ignore
            pc.increment()
            return False
        
        if op in ("sb", "sh", "sw", "sd"):
            sizes = {"sb": "b", "sh": "h", "sw": "w", "sd": "d"}
            mem.store(rf.read_register(instruction.rs1) + instruction.imm, # type: ignore
                      rf.read_register(instruction.rs2), sizes[op]) # type: ignore
            pc.increment()
            return False
        
        if op == "lui":
            self._write(instruction.rd, instruction.imm)
            pc.increment()
            return False
        
        if op == "auipc":
            self._write(instruction.rd, pc.get() + instruction.imm) # type: ignore
            pc.increment()
            return False
        
        if op in ("addi", "andi"):
            a = rf.read_register(instruction.rs1) # type: ignore

            if op == "addi":
                value = a + instruction.imm # type: ignore
            else:
                value = a & instruction.imm # type: ignore

            self._write(instruction.rd, value)
            pc.increment()
            return False
        
        if op in ("add", "sub", "and"):
            a, b = rf.read_register(instruction.rs1), rf.read_register(instruction.rs2) # type: ignore

            if op == "add":
                value = a + b
            elif op == "sub":
                value = a - b
            else:
                value = a & b

            self._write(instruction.rd, value)
            pc.increment()
            return False
        
        if op in ("slli", "sll", "srli", "srl", "srai", "sra"):
            a = rf.read_register(instruction.rs1) # type: ignore

            if op.endswith("i"):
                sh = instruction.imm & 0x1F # type: ignore
            else:
                sh = rf.read_register(instruction.rs2) & 0x1F # type: ignore
            
            if op in ("slli", "sll"):
                value = a << sh
            elif op in ("srli", "srl"):
                value = a >> sh
            else:
                value = s32(a) >> sh
            
            self._write(instruction.rd, value)
            pc.increment()
            return False
        
        if op == "jal":
            old = pc.get()
            self._write(instruction.rd, old + 4)
            pc.set(old + instruction.imm) # type: ignore
            return False
        
        if op == "jalr":
            old = pc.get()
            target = (rf.read_register(instruction.rs1) + instruction.imm) & ~1 # type: ignore
            self._write(instruction.rd, old + 4)
            pc.set(target)
            return False
        
        if op in ("beq", "bne", "blt", "bge", "bltu", "bgeu"):
            a, b = rf.read_register(instruction.rs1), rf.read_register(instruction.rs2) # type: ignore
            
            if op in ("blt", "bge"):
                a, b = s32(a), s32(b)
            
            cond = {"beq": a == b, "bne": a != b, "blt": a < b, "bge": a >= b,
                    "bltu": a < b, "bgeu": a >= b}[op]
            
            if cond:
                pc.set(pc.get() + instruction.imm)
            else:
                pc.set(pc.get() + 4)

            return False
        
        raise Exception(f"Unknown operation: {op}")