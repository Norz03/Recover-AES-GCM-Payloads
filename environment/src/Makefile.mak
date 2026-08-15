CC=gcc
CFLAGS=-Wall -Wextra -g

all: extractor

extractor: extractor.c
	$(CC) $(CFLAGS) -o extractor extractor.c

clean:
	rm -f extractor