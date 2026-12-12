class RegisterFile:
    def __init__(self):
        self.registers = [0] * 32

    def read_register(self, index: int) -> int:
        self._validate(index)
        return 0 if index == 0 else self.registers[index]

    def write_register(self, index: int, value: int):
        self._validate(index)
        if index != 0:
            self.registers[index] = value & 0xFFFFFFFF

    @staticmethod
    def _validate(index: int):
        if not isinstance(index, int) or not 0 <= index < 32:
            raise Exception("Register index must be between 0 and 31")