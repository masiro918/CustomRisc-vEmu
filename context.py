from registers import RegisterFile
from pc import ProgramCounter

class Context:
    def __init__(self) -> None:
        self.rf = None
        self.pc = None

    def save(self, rf: RegisterFile, pc: ProgramCounter):
        """ Saves the machine state. """

        self.rf = rf
        self.pc = pc

    def restore(self) -> tuple:
        """ Restores the machine state. """
        
        rf = self.rf
        self.rf = None
        pc = self.pc
        self.pc = None
        return rf, pc