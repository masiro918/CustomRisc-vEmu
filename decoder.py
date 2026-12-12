from dataclasses import dataclass


@dataclass
class Instruction:
    opcode: str
    rd: int | None = None
    rs1: int | None = None
    rs2: int | None = None
    imm: int | None = None
    funct3: int | None = None
    funct7: int | None = None
    label: str | None = None


def _sign_extend(value: int, bits: int) -> int:
    sign = 1 << (bits - 1)
    return value - (1 << bits) if value & sign else value


def decode_instruction(instruction_word: int) -> Instruction:
    word = instruction_word & 0xFFFFFFFF
    opcode = word & 0x7F
    rd = (word >> 7) & 0x1F
    funct3 = (word >> 12) & 0x7
    rs1 = (word >> 15) & 0x1F
    rs2 = (word >> 20) & 0x1F
    funct7 = (word >> 25) & 0x7F

    if word == 0x00100073:
        return Instruction("ebreak")

    if word == 0x00000073:
        return Instruction("ecall")

    if word == 0x10200073:
        return Instruction("sret")

    if opcode == 0x03:
        names = {0: "lb", 1: "lh", 2: "lw", 4: "lbu", 5: "lhu"}
        if funct3 not in names:
            raise Exception(f"Unsupported load funct3: {funct3}")
        imm = _sign_extend(word >> 20, 12)
        return Instruction(names[funct3], rd, rs1, imm=imm, funct3=funct3)

    if opcode == 0x13:
        imm = _sign_extend(word >> 20, 12)
        if funct3 == 0:
            if word == 0x00000013:
                return Instruction("nop")
            return Instruction("addi", rd, rs1, imm=imm, funct3=funct3)
        if funct3 == 7:
            return Instruction("andi", rd, rs1, imm=imm, funct3=funct3)
        if funct3 == 1 and funct7 == 0:
            return Instruction("slli", rd, rs1, imm=(word >> 20) & 0x1F, funct3=funct3, funct7=funct7)
        if funct3 == 5 and funct7 == 0:
            return Instruction("srli", rd, rs1, imm=(word >> 20) & 0x1F, funct3=funct3, funct7=funct7)
        if funct3 == 5 and funct7 == 0x20:
            return Instruction("srai", rd, rs1, imm=(word >> 20) & 0x1F, funct3=funct3, funct7=funct7)
        raise Exception("Unsupported OP-IMM instruction")

    if opcode == 0x33:
        names = {(0, 0): "add", (0, 0x20): "sub", (7, 0): "and",
                 (1, 0): "sll", (5, 0): "srl", (5, 0x20): "sra"}
        name = names.get((funct3, funct7))
        if name is None:
            raise Exception("Unsupported OP instruction")
        return Instruction(name, rd, rs1, rs2, funct3=funct3, funct7=funct7)

    if opcode == 0x23:
        names = {0: "sb", 1: "sh", 2: "sw"}
        if funct3 == 3:
            name = "sd"
        else:
            name = names.get(funct3)
        if name is None:
            raise Exception("Unsupported store instruction")
        imm = ((word >> 25) << 5) | ((word >> 7) & 0x1F)
        return Instruction(name, rs1=rs2, rs2=rs1, imm=_sign_extend(imm, 12), funct3=funct3)

    if opcode == 0x37:
        return Instruction("lui", rd, imm=word & 0xFFFFF000)

    if opcode == 0x17:
        return Instruction("auipc", rd, imm=word & 0xFFFFF000)

    if opcode == 0x6F:
        imm = (((word >> 31) & 1) << 20) | (((word >> 21) & 0x3FF) << 1)
        imm |= ((word >> 20) & 1) << 11
        imm |= ((word >> 12) & 0xFF) << 12
        return Instruction("jal", rd, imm=_sign_extend(imm, 21))

    if opcode == 0x67 and funct3 == 0:
        return Instruction("jalr", rd, rs1, imm=_sign_extend(word >> 20, 12), funct3=funct3)

    if opcode == 0x63:
        names = {0: "beq", 1: "bne", 4: "blt", 5: "bge", 6: "bltu", 7: "bgeu"}
        name = names.get(funct3)
        if name is None:
            raise Exception("Unsupported branch instruction")
        imm = (((word >> 31) & 1) << 12) | (((word >> 25) & 0x3F) << 5)
        imm |= (((word >> 8) & 0xF) << 1) | (((word >> 7) & 1) << 11)
        return Instruction(name, rs1=rs1, rs2=rs2, imm=_sign_extend(imm, 13), funct3=funct3)

    raise Exception(f"Unknown instruction word: 0x{word:08x}")


class InstructionDecoder:
    def decode_instruction(self, instruction_word: int) -> Instruction:
        return decode_instruction(instruction_word)