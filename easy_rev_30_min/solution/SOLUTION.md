# Solution for easy_rev_30_min

This document explains how to solve the `easy_rev_30_min` reverse engineering challenge.

## 1. Initial Analysis

Running the binary prompts for a password:

```
$ ./binary
Enter the password: test
Incorrect password.
```

## 2. Static Analysis

Using a tool like `strings` on the binary reveals the password:

```
$ strings binary
...
password123
...
```

## 3. Getting the Flag

Running the binary with the correct password prints the flag:

```
$ ./binary
Enter the password: password123
Correct password!
flag{r3v_ch4ll3ng3_1s_fun}
```

## 4. Deeper Analysis (Optional)

Opening the binary in a decompiler (like Ghidra or IDA) and navigating to the `main` function shows a `strcmp` call that compares the user's input with the hardcoded string "password123".

The `print_flag` function contains an array of bytes that are XORed with the key `0x42` to reveal the flag.
