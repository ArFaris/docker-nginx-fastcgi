#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(void) {
    const char *method = getenv("REQUEST_METHOD");
    if (method == NULL || strcmp(method, "GET") != 0) {
        printf("Status: 405 Method Not Allowed\r\nAllow: GET\r\n"
               "Content-Type: application/json\r\n\r\n"
               "{\"error\":\"method not allowed\"}\n");
        return 0;
    }
    printf("Content-Type: application/json\r\n"
           "Cache-Control: no-store\r\n\r\n"
           "{\"status\":\"ok\"}\n");
    return 0;
}
