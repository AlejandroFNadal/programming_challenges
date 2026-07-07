
#include <unordered_map>
class Solution{public : bool isAnagram(string s, string t){
    // lengths need to be the same
    if (s.length() != t.length()){return false;
}
else {
  // create a map of s
  string::iterator it;
  std::unordered_map<char, int> map_s;
  for (it = s.begin(); it != s.end(); it++) {
    auto val = map_s.find(*it);
    if (val == map_s.end()) {
      map_s[*it] = 1;
    } else {
      map_s[*it]++;
    }
  }
  string::iterator it_t;
  for (it_t = t.begin(); it_t != t.end(); it_t++) {
    auto val = map_s.find(*it_t);
    if (val == map_s.end() || val->second == 0) {
      return false;
    } else {
      map_s[*it_t]--;
    }
  }
}
return true;
}
}
;
