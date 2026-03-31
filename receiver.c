#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/types.h>
#include <sys/ipc.h>
#include <sys/msg.h>
#include <regex.h>

#define MAX_SIZE 8192

// Structura pentru coada de mesaje
struct msg_buffer {
    long msg_type;
    char msg_text[MAX_SIZE];
} message;

int main() {
    key_t key;
    int msgid;

    // Generam o cheie unica (compatibila cu aplicatia Python)
    key = 1234;

    // Cream/Accesăm coada de mesaje
    msgid = msgget(key, 0666 | IPC_CREAT);
    if (msgid == -1) {
        perror("msgget error - Message Queues require Linux/WSL environement");
        exit(EXIT_FAILURE);
    }

    printf("Aplicația C așteaptă un mesaj în coada de mesaje (System V)...\n");

    // Așteptăm să primim mesajul
    if (msgrcv(msgid, &message, sizeof(message.msg_text), 1, 0) == -1) {
        perror("msgrcv error");
        exit(EXIT_FAILURE);
    }

    printf("HTML recepționat (lungime %zu).\n", strlen(message.msg_text));

    // Validare utilizând librăria standard POSIX Regex (#include <regex.h>)
    printf("Se validează conținutul cu Regex...\n");
    
    regex_t regex;
    int reti;

    // Compilarea expresiei regulate: cel putin un tag <h1> si <p> prezente (simplificat)
    const char* pattern = "(<h1>.*</h1>.*<p>.*</p>)";
    reti = regcomp(&regex, pattern, REG_EXTENDED | REG_ICASE | REG_NEWLINE);
    if (reti) {
        fprintf(stderr, "Eroare la compilarea regex-ului.\n");
        exit(1);
    }

    // Executare expresie regulata
    reti = regexec(&regex, message.msg_text, 0, NULL, 0);
    if (!reti) {
        printf("Validare Regex: MATCHED! (Structura HTML valabilă).\n");
        
        // Scriere fisiere conform cerintei
        FILE *fp = fopen("output.html", "w");
        if (fp != NULL) {
            fputs(message.msg_text, fp);
            fclose(fp);
            printf("Fișier salvat cu succes în output.html\n");
        } else {
            perror("Eroare la deschiderea fișierului de ieșire");
        }
    } else if (reti == REG_NOMATCH) {
        printf("Validare Regex: NO MATCH (Conținutul nu respectă structura).\n");
    } else {
        char msgbuf[100];
        regerror(reti, &regex, msgbuf, sizeof(msgbuf));
        fprintf(stderr, "Eroare la executia regex: %s\n", msgbuf);
    }

    // Eliberarea memoriei regex
    regfree(&regex);

    // Distrugerea cozii de mesaje
    msgctl(msgid, IPC_RMID, NULL);

    return 0;
}
