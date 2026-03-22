#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <windows.h>
// #include <regex.h> // POSIX regex is not natively available on all Windows compilers
// Pentru compatibilitate pe Windows, limitam regexul la strstr deoarece GCC/MinGW-ul instalat poate sa nu il contina direct.

#define MAX_SIZE 8192

int validate_html(const char* content) {
    // Validare simpla ("regex-like") pentru compatibilitate cu Windows C
    if (strstr(content, "<html>") != NULL && 
        strstr(content, "<body>") != NULL && 
        strstr(content, "<h1>") != NULL) {
        return 1; // Valid
    }
    return 0; // Invalid
}

int main() {
    HANDLE hPipe;
    char buffer[MAX_SIZE];
    DWORD dwRead;

    // Folosim Named Pipes în loc de <sys/ipc.h> pentru o coadă de mesaje nativă pe Windows
    hPipe = CreateNamedPipeA(
        "\\\\.\\pipe\\html_msg_queue",
        PIPE_ACCESS_INBOUND,
        PIPE_TYPE_MESSAGE | PIPE_READMODE_MESSAGE | PIPE_WAIT,
        1,
        MAX_SIZE,
        MAX_SIZE,
        0,
        NULL
    );

    if (hPipe == INVALID_HANDLE_VALUE) {
        printf("Error: Could not create named pipe. Error code: %lu\n", GetLastError());
        return 1;
    }

    printf("Aplicația C așteaptă un mesaj în coada de mesaje Pipe...\n");

    // Așteaptă conectarea aplicației Python și primirea mesajului
    if (ConnectNamedPipe(hPipe, NULL) != FALSE) {
        if (ReadFile(hPipe, buffer, MAX_SIZE - 1, &dwRead, NULL) != FALSE) {
            buffer[dwRead] = '\0';
            printf("HTML recepționat (lungime %lu).\n", dwRead);

            // Validare
            printf("Se validează conținutul...\n");
            
            if (validate_html(buffer)) {
                printf("Validare Regex/Tag-uri: MATCHED!\n");
                
                // Scriere in fisier
                FILE *fp = fopen("output.html", "w");
                if (fp != NULL) {
                    fputs(buffer, fp);
                    fclose(fp);
                    printf("Salvat cu succes în output.html\n");
                } else {
                    perror("Eroare la deschiderea fișierului");
                }
            } else {
                printf("Validare Regex/Tag-uri: NO MATCH (structură invalidă)\n");
            }
        }
    }

    DisconnectNamedPipe(hPipe);
    CloseHandle(hPipe);

    return 0;
}
