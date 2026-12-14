import argparse

from decoder import InstructionDecoder
from executor import InstructionExecutor
from mmu import MMU
from memory import Memory
from pc import ProgramCounter
from registers import RegisterFile

MEM_SIZE = 1024 * 1024 * 2


class Emulator:
    def __init__(self, memory_size=MEM_SIZE):
        self.pc = ProgramCounter()
        self.decoder = InstructionDecoder()
        self.register_file = RegisterFile()
        self.mmu = self.init_mmu()
        self.memory = Memory(memory_size, self.mmu)
        self.executor = InstructionExecutor(self.register_file, self.memory, self.pc)
        self._startpoint = 0x10054

    def init_mmu(self) -> MMU:
        mmu=MMU()
        mmu.set_base(0)
        mmu.set_limit(MEM_SIZE)
        return mmu

    def load_program(self, file_name: str):
        f=open(file_name, "rb")
        content = f.read()
        f.close()

        self.memory.store_bytes(self._startpoint, content)

    def run(self):
        self.pc.set(self._startpoint)

        cycles = 0
        while True:
            try:
                index = self.pc.get()
                ins = self.memory.load_u32(index)
                instruction = self.decoder.decode_instruction(ins)
                if self.executor.execute(instruction, debug=False):
                    return
                cycles += 1
            except Exception as e:
                if str(e) == "exit":
                    return
                if str(e) == "MMU Exception":
                    print("Memory access violation")
                    return
                print(str(e))

    @property
    def registers(self):
        return self.register_file

if __name__ == "__main__":
    emu = Emulator()
    parser = argparse.ArgumentParser()
    parser.add_argument("--kernel", required=True, help="Path to kernel file")
    args = parser.parse_args()
    emu.load_program(args.kernel)
    emu.run()
