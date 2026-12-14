import os

def read_output():
    f=open("output.dat")
    data=f.read()
    f.close()

    os.system("rm output.dat")

    return data

def test_case1():
    os.system("riscv64-raw-as test_programs/hello_world_loop.s")
    os.system("python3 emulator.py --kernel=a.out > output.dat")

    assert """hello world
hello world
hello world
hello world
hello world
hello world
hello world
hello world
hello world
hello world
""" in read_output()

def test_case2():
    os.system("riscv64-raw-as test_programs/hello_world_input.s")
    os.system("echo 'moi' | python3 emulator.py --kernel=a.out > output.dat")

    assert """Anna syote: 
moi
moi
""" in read_output()

def test_case3():
    os.system("riscv64-raw-as test_programs/load_program.s")
    os.system("python3 emulator.py --kernel=a.out > output.dat")

    assert """hello world from parent
hello world from child
""" in read_output()

def test_case4():
    os.system("riscv32-raw-as test_programs/mmu_test.s")
    os.system("python3 emulator.py --kernel=a.out > output.dat")

    assert """Memory access violation
""" in read_output()

def test_case5():
    os.system("riscv32-raw-as test_programs/syscall_trap.s")
    os.system("python3 emulator.py --kernel=a.out > output.dat")

    assert """hello world from s-mode
hello world from u-mode
""" in read_output()


def test_case6():
    os.system("riscv64-raw-as test_programs/ecall_22_test.s")
    os.system("python3 emulator.py --kernel=a.out > output.dat")

    assert """ecall_22 toimii
""" in read_output()


def test_case7():
    os.system("riscv32-raw-as test_programs/full_feature_test.s")
    os.system("python3 emulator.py --kernel=a.out > output.dat")

    output = read_output()

    assert "FULL TEST START\n" in output
    assert "ARITH_OK\n" in output
    assert "SHIFT_OK\n" in output
    assert "BRANCH_OK\n" in output
    assert "CALL_OK\n" in output
    assert "IO_OK\n" in output
    assert "FULL TEST DONE\n" in output
    assert "FAIL\n" not in output

def test_case8():
    os.system("riscv32-raw-as test_programs/file_ops_test.s")
    os.system("python3 emulator.py --kernel=a.out > output.dat")

    output = read_output()

    assert "Hello world!\n" in output
    assert "The file was removed!\n" in output

def test_case9():
    os.system("riscv32-raw-as test_programs/http_get.s")
    os.system("python3 emulator.py --kernel=a.out > output.dat")

    output = read_output()

    assert "<!doctype html>" in output
    assert "</body></html>" in output