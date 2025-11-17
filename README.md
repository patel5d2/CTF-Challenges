# CTF Challenges

This repository contains a collection of CTF (Capture The Flag) challenges of varying difficulty and categories.

## How to Run the Challenges

Each challenge is self-contained in its own directory and includes a `README.md` with detailed instructions. Here is a quick overview:

### Easy Crypto Caesar

1.  Navigate to the `easy_crypto_caesar/challenge` directory.
2.  Examine the `message.txt` file.

### Easy Rev 30 Min

1.  Navigate to the `easy_rev_30_min/challenge` directory.
2.  Compile the binary using `make`.
3.  Run the binary: `./main`

### Hard Rev VM

1.  Navigate to the `hard_rev_vm/challenge` directory.
2.  Compile the vm using `make`.
3.  Run the vm with the bytecode: `./vm program.bin`

### Medium Web SQLi

1.  Navigate to the `medium_web_sqli/challenge` directory.
2.  Build the Docker image: `docker build -t medium_web_sqli .`
3.  Run the Docker container: `docker run -p 8080:8080 medium_web_sqli`
4.  The application will be available at `http://localhost:8080`.

## Context7 Help

If you need help with the technologies and concepts used in these challenges, you can use [Context7](https://context7.com/) with your AI assistant. Simply include `use context7 to explain ...` in your prompt.

For example:
- `use context7 to explain python codecs module`
- `use context7 to explain gcc`
- `use context7 to explain Docker`
- `use context7 to explain SQL injection`

## Challenges

Here is a list of the challenges in this repository:

-   [**Easy Crypto Caesar**](./easy_crypto_caesar/README.md) - A simple cryptography challenge.
-   [**Easy Rev 30 Min**](./easy_rev_30_min/README.md) - An easy reverse engineering challenge.
-   [**Hard Rev VM**](./hard_rev_vm/README.md) - A hard reverse engineering challenge involving a custom virtual machine.
-   [**Medium Web SQLi**](./medium_web_sqli/README.md) - A medium web challenge focused on SQL injection.
