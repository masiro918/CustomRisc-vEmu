def u32(value):
    return value & 0xFFFFFFFF

def s32(value):
    value &= 0xFFFFFFFF
    if value & 0x80000000:
        return value - 0x100000000  
    else: 
        return value