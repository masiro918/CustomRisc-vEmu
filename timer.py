from context import Context
from registers import RegisterFile
from pc import ProgramCounter

class Timer:
    def __init__(self) -> None:
        self.status = False

    def enable(self):
        self.status = True

    def disable(self):
        self.status = False

    def get_trap_addr(self) -> int:
        return self._trap_addr

    def set_trap_addr(self, trap_addr: int):
        self._trap_addr = trap_addr