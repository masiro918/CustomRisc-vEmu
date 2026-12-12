from mmu import MMU

class Memory:
    def __init__(self, size=1024 * 1024, mmu=MMU()):
        self._mmu = mmu
        if size < 0:
            raise Exception("Memory size must be non-negative")
        self.data = bytearray(size)

    def _spec(self, size: str):
        specs = {
            "b": (1, True), "byte": (1, True),
            "bu": (1, False), "ubyte": (1, False),
            "h": (2, True), "half": (2, True),
            "hu": (2, False), "uhalf": (2, False),
            "w": (4, True), "word": (4, True),
            "d": (8, False), "double": (8, False),
        }
        
        if size not in specs:
            raise Exception(f"Invalid memory size: {size}")
        return specs[size]

    def _check(self, address: int, width: int):
        if not isinstance(address, int) or not isinstance(width, int):
            raise Exception("Address and width must be integers")
        if width < 0:
            raise Exception("Width must be non-negative")
        if address < 0 or address + width > len(self.data):
            raise Exception(f"Invalid memory address: {hex(address)}")

    def _load_int(self, address: int, width: int, signed: bool = False) -> int:
        self._check(address, width)
        return int.from_bytes(self.data[address:address + width], "little", signed=signed)

    def _store_int(self, address: int, value: int, width: int):
        self._check(address, width)
        mask = (1 << (width * 8)) - 1
        self.data[address:address + width] = (value & mask).to_bytes(width, "little")


    def load(self, address: int, size: str = "w") -> int:
        width, signed = self._spec(size)
        address = self._mmu.check_addr(address)
        return self._load_int(address, width, signed=signed)

    def store(self, address: int, value: int, size: str = "w"):
        width, _ = self._spec(size)
        address = self._mmu.check_addr(address)
        self._store_int(address, value, width)

    def load_byte(self, address: int, signed: bool = False) -> int:
        address = self._mmu.check_addr(address)
        return self._load_int(address, 1, signed=signed)

    def store_byte(self, address: int, value: int):
        address = self._mmu.check_addr(address)
        self._store_int(address, value, 1)

    def load_u32(self, address: int) -> int:
        address = self._mmu.check_addr(address)
        return self._load_int(address, 4, signed=False)

    def store_u32(self, address: int, value: int):
        address = self._mmu.check_addr(address)
        self._store_int(address, value, 4)

    def load_bytes(self, address: int, length: int) -> bytes:
        address = self._mmu.check_addr(address)
        self._check(address, length)
        return bytes(self.data[address:address + length])

    def store_bytes(self, address: int, values: bytes | bytearray):
        address = self._mmu.check_addr(address)
        width = len(values)
        self._check(address, width)
        self.data[address:address + width] = values

