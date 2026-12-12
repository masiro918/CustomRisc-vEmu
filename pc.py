class ProgramCounter:
    def __init__(self, value: int = 0):
        self.pc = value

    def get(self) -> int:
        return self.pc

    def set(self, value: int):
        if not isinstance(value, int):
            raise Exception("Program counter must be an integer")
        self.pc = value & 0xFFFFFFFF

    def increment(self, step: int = 4):
        self.set(self.pc + step)