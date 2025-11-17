#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define STACK_SIZE 256
#define MEM_SIZE 256

// Opcodes
#define PUSH 0x01
#define POP 0x02
#define ADD 0x03
#define SUB 0x04
#define XOR 0x05
#define JMP 0x06
#define JZ 0x07
#define CMP 0x08
#define PRINT 0x09
#define LOAD_FLAG 0x0A
#define HALT 0xFF

int stack[STACK_SIZE];
int sp = -1;

unsigned char memory[MEM_SIZE];
int ip = 0;

int registers[4] = {0};

void push(int value) {
    stack[++sp] = value;
}

int pop() {
    return stack[sp--];
}

void load_program(const char* filename) {
    FILE* f = fopen(filename, "rb");
    if (!f) {
        printf("Failed to open program file.\n");
        exit(1);
    }
    fread(memory, 1, MEM_SIZE, f);
    fclose(f);
}

void run() {
    while (ip < MEM_SIZE) {
        unsigned char instruction = memory[ip++];
        switch (instruction) {
            case PUSH: {
                int value = memory[ip++];
                push(value);
                break;
            }
            case POP: {
                pop();
                break;
            }
            case ADD: {
                int a = pop();
                int b = pop();
                push(a + b);
                break;
            }
            case SUB: {
                int b = pop();
                int a = pop();
                push(a - b);
                break;
            }
            case XOR: {
                int a = pop();
                int b = pop();
                push(a ^ b);
                break;
            }
            case JMP: {
                ip = memory[ip];
                break;
            }
            case JZ: {
                int value = pop();
                if (value == 0) {
                    ip = memory[ip];
                } else {
                    ip++;
                }
                break;
            }
            case CMP: {
                int a = pop();
                int b = pop();
                push(a == b);
                break;
            }
            case PRINT: {
                printf("%c", pop());
                break;
            }
            case LOAD_FLAG: {
                char encoded_flag[] = {0x1a, 0x1c, 0x1d, 0x1f, 0x4a, 0x0b, 0x2b, 0x2d, 0x4a, 0x0f, 0x1d, 0x1f, 0x4a, 0x09, 0x2b, 0x2c, 0x2d, 0x4a, 0x1d, 0x1f, 0x1a, 0x1c, 0x6d};
                for (int i = 0; i < sizeof(encoded_flag); i++) {
                    push(encoded_flag[i]);
                }
                break;
            }
            case HALT: {
                return;
            }
            default: {
                printf("Unknown instruction: 0x%02x\n", instruction);
                return;
            }
        }
    }
}

int main(int argc, char* argv[]) {
    if (argc != 2) {
        printf("Usage: %s <program.bin>\n", argv[0]);
        return 1;
    }
    load_program(argv[1]);
    run();
    return 0;
}
