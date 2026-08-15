#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* C steganography extractor stub */
int main(int argc, char **argv) {
    if (argc < 2) return 1;
    
    FILE *f = fopen(argv[1], "rb");
    if (!f) return 1;
    
    /* Intentionally unsafe read that will segfault on corrupted chunks */
    char buffer[10];
    fseek(f, 5000, SEEK_SET); 
    fread(buffer, 1, 20000, f); 
    
    fclose(f);
    return 0;
}