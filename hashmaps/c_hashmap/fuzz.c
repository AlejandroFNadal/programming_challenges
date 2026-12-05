#include "hashmap.h"
#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
int main(void) {
  srand(7);
  for (int round = 0; round < 200; round++) {
    hashmap *m = hm_new(round % 2 ? hash_bad : hash_fnv1a);
    int model[60], have[60] = {0}; size_t n = 0;
    for (int op = 0; op < 400; op++) {
      int k = rand() % 60, v = rand(), out;
      char key[8]; snprintf(key, sizeof key, "%d", k * 7);
      switch (rand() % 3) {
      case 0: hm_put(m, key, v); n += !have[k]; have[k] = 1; model[k] = v; break;
      case 1: assert(hm_remove(m, key) == (have[k] == 1)); n -= have[k]; have[k] = 0; break;
      case 2: assert(hm_get(m, key, &out) == (have[k] == 1)); if (have[k]) assert(out == model[k]); break;
      }
      assert(hm_size(m) == n);
    }
    hm_free(m);
  }
  puts("fuzz OK");
}
