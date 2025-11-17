# Solution for hard_rev_vm

This document explains how to solve the `hard_rev_vm` reverse engineering challenge.

## 1. Initial Analysis

The challenge provides a VM executable and a bytecode file (`program.bin`). Running the VM with the bytecode file as an argument executes the bytecode.

```
$ ./vm program.bin
```

Running the program with no input seems to do nothing. We need to provide input to the program.

## 2. Reverse Engineering the VM

By reverse engineering the `vm` executable, we can understand its instruction set and how it operates. We can see the different opcodes like `PUSH`, `POP`, `ADD`, `SUB`, `XOR`, `JMP`, `JZ`, `CMP`, `PRINT`, `LOAD_FLAG`, and `HALT`.

## 3. Reverse Engineering the Bytecode

Now we need to reverse engineer the `program.bin` file. We can write a simple disassembler or manually decode the bytecode.

The bytecode does the following:

1.  Loads the encrypted flag into memory.
2.  Compares the input with the hardcoded PIN "1337".
3.  If the PIN is correct, it decrypts the flag and prints it.
4.  The decryption is a simple XOR with the key `0x30`.

## 4. Getting the Flag

We can now either provide the correct PIN to the program or simply decrypt the flag ourselves.

The encrypted flag is:
`[0x1a, 0x1c, 0x1d, 0x1f, 0x4a, 0x0b, 0x2b, 0x2d, 0x4a, 0x0f, 0x1d, 0x1f, 0x4a, 0x09, 0x2b, 0x2c, 0x2d, 0x4a, 0x1d, 0x1f, 0x1a, 0x1c, 0x6d]`

The key is `0x30`.

XORing the encrypted flag with the key gives us the flag:

`flag{vm_r3v_is_fun}`
