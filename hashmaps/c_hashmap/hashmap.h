/* String -> int hash map with separate chaining (a linked list per bucket). */
#ifndef HASHMAP_H
#define HASHMAP_H
#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

typedef uint64_t (*hash_fn)(const char *key);

typedef struct hashmap hashmap;   /* you define the struct in hashmap.c */

/* hash: the hash function to use (lets you swap a good one for a bad one). */
hashmap *hm_new(hash_fn hash);
void     hm_free(hashmap *m);

/* Insert or overwrite. The map keeps its own copy of key. Returns false only if out of memory. */
bool   hm_put(hashmap *m, const char *key, int value);
/* Returns true and sets *out if found. */
bool   hm_get(const hashmap *m, const char *key, int *out);
/* Returns true if the key existed. */
bool   hm_remove(hashmap *m, const char *key);
size_t hm_size(const hashmap *m);

/* Number of buckets right now. */
size_t hm_buckets(const hashmap *m);

/* Hash functions (implement both in hashmap.c). */
uint64_t hash_fnv1a(const char *key);   /* FNV-1a, 64 bit */
uint64_t hash_bad(const char *key);     /* deliberately terrible: return the key's length */
#endif
