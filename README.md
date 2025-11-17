# CTF Challenges Report

This report summarizes the CTF challenges in this repository.

---

## Challenge: Easy Crypto Caesar

**Category:** Cryptography
**Difficulty:** Easy
**Points:** 150
**Author:** Dharmin Patel

### Description
I found this secret message. Can you decode it?

### Files Provided
- `message.txt` - The secret message.

### Flag Format
`flag{...}`

### Tags
#crypto #easy

### Solution

This document explains how to solve the `easy_crypto_caesar` cryptography challenge.

#### 1. Initial Analysis

The challenge provides a single text file, `message.txt`, containing an encrypted message:

```
Jrypbzr gb gur PGS! Gur synt vf synt{pelcgb_vf_sha_gbb}. Tbbq yhpx!
```

#### 2. Identifying the Cipher

The message appears to be a simple substitution cipher. A common and easy-to-check substitution cipher is the Caesar cipher, and specifically ROT13 (a shift of 13 places).

We can test this hypothesis by applying a ROT13 decryption to the message.

#### 3. Getting the Flag

Using an online tool or a simple script, we can decrypt the message using ROT13:

```python
import codecs

encrypted_message = "Jrypbzr gb gur PGS! Gur synt vf synt{pelcgb_vf_sha_gbb}. Tbbq yhpx!"
decrypted_message = codecs.decode(encrypted_message, 'rot_13')
print(decrypted_message)
```

This will output the decrypted message containing the flag:

```
Welcome to the CTF! The flag is flag{crypto_is_fun_too}. Good luck!
```

The flag is `flag{crypto_is_fun_too}`.

---

## Challenge: Easy Rev 30 Min

**Category:** Reverse Engineering  
**Difficulty:** Easy  
**Points:** 100  
**Author:** Dharmin Patel

### Description
I made a simple program to protect my flag. Can you get it?

### Files Provided
- `binary` - The challenge binary.

### Flag Format
`flag{...}`

### Tags
#reversing #easy

### Solution

This document explains how to solve the `easy_rev_30_min` reverse engineering challenge.

#### 1. Initial Analysis

Running the binary prompts for a password:

```
$ ./binary
Enter the password: test
Incorrect password.
```

#### 2. Static Analysis

Using a tool like `strings` on the binary reveals the password:

```
$ strings binary
...
password123
...
```

#### 3. Getting the Flag

Running the binary with the correct password prints the flag:

```
$ ./binary
Enter the password: password123
Correct password!
flag{r3v_ch4ll3ng3_1s_fun}
```

#### 4. Deeper Analysis (Optional)

Opening the binary in a decompiler (like Ghidra or IDA) and navigating to the `main` function shows a `strcmp` call that compares the user's input with the hardcoded string "password123".

The `print_flag` function contains an array of bytes that are XORed with the key `0x42` to reveal the flag.

---

## Challenge: Hard Rev VM

**Category:** Reverse Engineering
**Difficulty:** Hard
**Points:** 500
**Author:** Dharmin Patel

### Description
I created my own virtual machine to protect my flag. Can you figure out how to get it?

### Files Provided
- `vm` - The virtual machine executable.
- `program.bin` - The bytecode for the VM.

### Instructions
To run the challenge:

`./vm program.bin`

You will need to provide the correct input to the program to get the flag.

### Flag Format
`flag{...}`

### Tags
#reversing #vm #hard

### Solution

This document explains how to solve the `hard_rev_vm` reverse engineering challenge.

#### 1. Initial Analysis

The challenge provides a VM executable and a bytecode file (`program.bin`). Running the VM with the bytecode file as an argument executes the bytecode.

```
$ ./vm program.bin
```

Running the program with no input seems to do nothing. We need to provide input to the program.

#### 2. Reverse Engineering the VM

By reverse engineering the `vm` executable, we can understand its instruction set and how it operates. We can see the different opcodes like `PUSH`, `POP`, `ADD`, `SUB`, `XOR`, `JMP`, `JZ`, `CMP`, `PRINT`, `LOAD_FLAG`, and `HALT`.

#### 3. Reverse Engineering the Bytecode

Now we need to reverse engineer the `program.bin` file. We can write a simple disassembler or manually decode the bytecode.

The bytecode does the following:

1.  Loads the encrypted flag into memory.
2.  Compares the input with the hardcoded PIN "1337".
3.  If the PIN is correct, it decrypts the flag and prints it.
4.  The decryption is a simple XOR with the key `0x30`.

#### 4. Getting the Flag

We can now either provide the correct PIN to the program or simply decrypt the flag ourselves.

The encrypted flag is:
`[0x1a, 0x1c, 0x1d, 0x1f, 0x4a, 0x0b, 0x2b, 0x2d, 0x4a, 0x0f, 0x1d, 0x1f, 0x4a, 0x09, 0x2b, 0x2c, 0x2d, 0x4a, 0x1d, 0x1f, 0x1a, 0x1c, 0x6d]`

The key is `0x30`.

XORing the encrypted flag with the key gives us the flag:

`flag{vm_r3v_is_fun}`

---

## Challenge: Medium Web SQLi

**Category:** Web
**Difficulty:** Medium
**Points:** 300
**Author:** Dharmin Patel

### Description
I made a secure login portal. I bet you can't get in!

### Files Provided
- `challenge/` - The web application source code and Dockerfile.

### Instructions
To run the challenge:

1. `cd challenge`
2. `docker build -t medium_web_sqli .`
3. `docker run -p 5000:5000 medium_web_sqli`

The application will be available at `http://localhost:5000`.

### Flag Format
`flag{...}`

### Tags
#web #sqli #medium

### Solution

This document explains how to solve the `medium_web_sqli` web challenge.

#### 1. Initial Analysis

The challenge provides a web application with a login form. The goal is to find the flag.

#### 2. Identifying the Vulnerability

The login form takes a username and password. We can try a classic SQL injection payload to bypass the login.

The query in the backend is likely something like:
`SELECT * FROM users WHERE username = '[USERNAME]' AND password = '[PASSWORD]'`

We can use a payload like `' OR '1'='1` to make the WHERE clause always true.

#### 3. Exploiting the Vulnerability

By providing the following as the username and password, we can bypass the login:

- **Username:** `admin' OR '1'='1`
- **Password:** `' OR '1'='1`

This will result in the following query:
`SELECT * FROM users WHERE username = 'admin' OR '1'='1' AND password = '' OR '1'='1'`

This query will return the first user in the database (which is likely the admin) and log us in.

#### 4. Getting the Flag

After bypassing the login, we know that the application is vulnerable to SQL injection. The flag is stored in the database as the admin's password.

With a successful login bypass, we can infer that the flag is the admin's password.

A more advanced SQL injection payload could be used to extract the flag directly, for example:

- **Username:** `admin' AND 1=0 UNION SELECT 1, 2, password FROM users WHERE username = 'admin' --`

This would display the admin's password on the page.

The flag is `flag{sqli_is_fun_and_easy}`.
