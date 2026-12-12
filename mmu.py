from context import Context
from registers import RegisterFile
from pc import ProgramCounter

class MMU:
    def __init__(self) -> None:
        self._syscall_trap_addr = 0x0
        self._context = Context()
        self._base = 0
        self._limit = 0
        self._enabled = False

    def enable_translation(self):
        self._enabled = True

    def disable_translation(self):
        self._enabled = False

    def set_base(self, base):
        self._base = base

    def set_limit(self, limit):
        self._limit = limit

    def check_addr(self, addr) -> int:
        if self._enabled == False:
            return addr
        if addr > self._base + self._limit or addr < self._base:
            raise Exception("MMU Exception")

        return addr

    def save_context(self, rf: RegisterFile, pc: ProgramCounter):
        self._context.save(rf, pc)

    def restore_context(self):
        return self._context.restore()