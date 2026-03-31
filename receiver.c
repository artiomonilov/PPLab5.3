#include <stdio.h>
#include <stdlib.h>
#include <string.h>

// TODO: Include librăriile necesare pentru sys/ipc.h, sys/msg.h și regex.h

#define MAX_SIZE 8192

// TODO: Definește structura pentru coada de mesaje `msg_buffer`

int main() {
    printf("Aplicația C a pornit și este gata să fie implementată...\n");

    // TODO: (1) Generează cheia unică sau asigneaz-o (ex: key = 1234)

    // TODO: (2) Creează sau accesează coada de mesaje (msgget)

    // TODO: (3) Așteaptă să primești mesajul (msgrcv)

    // TODO: (4) Validează conținutul utilizând expresii regulate (regcomp, regexec) din <regex.h>
    
    // TODO: (5) Dacă este corect sub format HTML, scrie-l în fisierul output.html (fopen, fputs)

    // TODO: (6) Distruge coada de mesaje la final (msgctl cu IPC_RMID)

    return 0;
}
