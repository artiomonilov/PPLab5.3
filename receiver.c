#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/types.h>
#include <sys/ipc.h>
#include <sys/msg.h>
#include <regex.h>

#define MAX_SIZE 8192

struct msg_buffer {
    long msg_type;
    char msg_text[MAX_SIZE];
} message;

int main() {
    key_t key = 1234;
    int msgid;

    msgid = msgget(key, 0666 | IPC_CREAT);
    if (msgid == -1) {
        perror("msgget a esuat");
        exit(1);
    }

    printf("Asteptam mesaje in coada...\n");

    if (msgrcv(msgid, &message, sizeof(message.msg_text), 1, 0) == -1) {
        perror("msgrcv a esuat");
        exit(1);
    }

    printf("Mesaj primit: %zu bytes.\n", strlen(message.msg_text));

    regex_t regex;
    int reti;
    const char* pattern = "(<h1>.*</h1>.*<p>.*</p>)";

    reti = regcomp(&regex, pattern, REG_EXTENDED | REG_ICASE | REG_NEWLINE);
    if (reti) {
        fprintf(stderr, "Eroare la compilarea regex\n");
        exit(1);
    }

    reti = regexec(&regex, message.msg_text, 0, NULL, 0);
    if (!reti) {
        printf("Validare Regex: SUCCES\n");
        
        FILE *fp = fopen("output.html", "w");
        if (fp != NULL) {
            fputs(message.msg_text, fp);
            fclose(fp);
            printf("Fisier salvat cu succes in output.html\n");
        } else {
            perror("Eroare deschidere fisier output");
        }
    } else if (reti == REG_NOMATCH) {
        printf("Validare Regex: ESUAT\n");
    }

    regfree(&regex);
    msgctl(msgid, IPC_RMID, NULL);

    return 0;
}
