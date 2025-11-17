#include <stdio.h>
#include <string.h>

void print_flag() {
    char encoded_flag[] = {0x24, 0x2e, 0x23, 0x25, 0x5c, 0x11, 0x3d, 0x3f, 0x5c, 0x17, 0x2b, 0x23, 0x2e, 0x2e, 0x3d, 0x36, 0x25, 0x3d, 0x5c, 0x1b, 0x3f, 0x5c, 0x27, 0x3c, 0x36, 0x7f};
    char key = 0x42;
    for (int i = 0; i < sizeof(encoded_flag); i++) {
        printf("%c", encoded_flag[i] ^ key);
    }
    printf("\n");
}

int main() {
    char password[20];
    printf("Enter the password: ");
    scanf("%s", password);

    if (strcmp(password, "password123") == 0) {
        printf("Correct password!\n");
        print_flag();
    } else {
        printf("Incorrect password.\n");
    }

    return 0;
}

