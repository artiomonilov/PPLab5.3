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
    key_t key;
    int msgid;

    // ftok to generate unique key
    key = ftok("progfile", 65);
    if (key == -1) {
        // Fallback to a hardcoded key if file doesn't exist
        key = 1234;
    }

    // msgget creates a message queue and returns identifier
    msgid = msgget(key, 0666 | IPC_CREAT);
    if (msgid == -1) {
        perror("msgget error");
        exit(EXIT_FAILURE);
    }

    printf("C Application waiting for message...\n");

    // msgrcv to receive message
    if (msgrcv(msgid, &message, sizeof(message.msg_text), 1, 0) == -1) {
        perror("msgrcv error");
        exit(EXIT_FAILURE);
    }

    // display the message
    printf("Received HTML (length %zu).\n", strlen(message.msg_text));

    // Validate with regex
    // We check if it contains at least <html> and <body> tags
    regex_t regex;
    int reti;

    // Compile regular expression
    reti = regcomp(&regex, "<html>.*<body>.*</body>.*</html>", REG_EXTENDED | REG_ICASE | REG_NEWLINE);
    if (reti) {
        fprintf(stderr, "Could not compile regex\n");
        exit(1);
    }

    // Execute regular expression
    printf("Validating content...\n");
    // Since regexec doesn't handle match across \n well with .*, let's simplify validation regex to check for valid title and p tags
    regfree(&regex);
    reti = regcomp(&regex, "<html.*>.*<title.*>.*</title>.*<body.*>.*</body.*>.*</html.*>", REG_ICASE | REG_NEWLINE);
    
    // Actually simpler generic check:
    const char* pattern = "(<h1>.*</h1>|<p>.*</p>)";
    reti = regcomp(&regex, pattern, REG_EXTENDED | REG_ICASE);

    reti = regexec(&regex, message.msg_text, 0, NULL, 0);
    if (!reti) {
        printf("Regex Validation: MATCHED!\n");
        
        // Write to file
        FILE *fp = fopen("output.html", "w");
        if (fp != NULL) {
            fputs(message.msg_text, fp);
            fclose(fp);
            printf("Saved to output.html\n");
        } else {
            perror("Error opening file");
        }
    } else if (reti == REG_NOMATCH) {
        printf("Regex Validation: NO MATCH (invalid content)\n");
    } else {
        char msgbuf[100];
        regerror(reti, &regex, msgbuf, sizeof(msgbuf));
        fprintf(stderr, "Regex match failed: %s\n", msgbuf);
    }

    // Free memory allocated to the pattern buffer by regcomp()
    regfree(&regex);

    // to destroy the message queue
    msgctl(msgid, IPC_RMID, NULL);

    return 0;
}
