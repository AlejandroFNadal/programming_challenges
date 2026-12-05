/*
 * String -> int hash map with separate chaining, 16 fixed buckets.
 *
 * FNV-1a 64: h = 14695981039346656037; for each byte b: h ^= b; h *=
 * 1099511628211;
 */
#include "hashmap.h"
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

struct node {
  char *key;
  int value;
  struct node *next;
} node;

struct hashmap {
  int size;
  int length;
  uint64_t (*hashing_func)(const char *key);
  struct node **buckets;
};

uint64_t hash_bad(const char *key) { return strlen(key); }
hashmap *hm_new(hash_fn hash) {
  struct node **buckets = calloc(16, sizeof(struct node *));
  struct hashmap *map = calloc(1, sizeof(struct hashmap));
  map->size = 0;
  map->length = 16;
  map->buckets = buckets;
  map->hashing_func = hash;
  return map;
}

size_t hm_size(const hashmap *m) { return m->size; }

uint64_t hash_fnv1a(const char *key) {
  unsigned long long h = 14695981039346656037;
  int len = strlen(key);
  for (int i = 0; i < len; i++) {
    h ^= key[i];
    h *= 1099511628211;
  }
  return h;
}
bool hm_put(hashmap *m, const char *key, int value) {
  uint64_t hashed_key = m->hashing_func(key) % m->length;
  /*
  if (m->buckets[hashed_key] == NULL) {
    // the bucket does not exist, we create it through the first node
    m->buckets[hashed_key] = calloc(1, sizeof(struct node));
    // m->length++;
    m->buckets[hashed_key]->next = NULL;
  }*/
  struct node *ptr = m->buckets[hashed_key];
  while (ptr != NULL && (ptr->key != NULL && strcmp(ptr->key, key) != 0)) {
    ptr = ptr->next;
  }
  if (ptr == NULL) {
    // not present, we create the node
    ptr = calloc(1, sizeof(struct node));
    m->size++;
    ptr->next = m->buckets[hashed_key];
    ptr->key = strdup(key);
    m->buckets[hashed_key] = ptr;
  }
  ptr->value = value;
  return true;
}
bool hm_get(const hashmap *m, const char *key, int *out) {

  uint64_t hashed_key = m->hashing_func(key) % m->length;
  struct node *ptr = m->buckets[hashed_key];
  while (ptr != NULL && strcmp(ptr->key, key) != 0) {
    ptr = ptr->next;
  }
  if (ptr == NULL) {
    return false;
  } else {
    *out = ptr->value;
    return true;
  }
}

size_t hm_buckets(const hashmap *m) { return m->length; }
void hm_free(hashmap *m) {
  for (int i = 0; i < m->length; i++) {
    struct node *ptr = m->buckets[i];
    struct node *next = ptr;
    while (ptr != NULL) {
      next = ptr->next;
      free(ptr->key);
      free(ptr);
      ptr = next;
    }
  }
  free(m->buckets);
  free(m);
}

bool hm_remove(hashmap *m, const char *key) {
  // not yet
  uint64_t hashed_key = m->hashing_func(key) % m->length;
  struct node *ptr = m->buckets[hashed_key];
  struct node *prev = m->buckets[hashed_key];
  while (ptr != NULL && strcmp(ptr->key, key) != 0) {
    prev = ptr;
    ptr = ptr->next;
  }
  if (ptr == NULL) {
    return false;
  } else {
    // first item
    if (ptr == m->buckets[hashed_key]) {
      m->buckets[hashed_key] = ptr->next;
    } else {
      prev->next = ptr->next;
    }
    m->size--;
    free(ptr->key);
    free(ptr);
    return true;
  }
}
