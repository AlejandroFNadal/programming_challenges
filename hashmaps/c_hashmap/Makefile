CFLAGS = -std=c11 -D_POSIX_C_SOURCE=200809L -Wall -Wextra -g

# random puts, gets and removes checked against a simple array, under AddressSanitizer
test: hashmap.c fuzz.c hashmap.h
	$(CC) $(CFLAGS) -fsanitize=address,undefined -o fuzz hashmap.c fuzz.c && ./fuzz

.PHONY: test
