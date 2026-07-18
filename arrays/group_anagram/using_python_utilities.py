class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams: dict[str, list[str]]= {} 
        def dict_to_canonical_form(input: dict) -> tuple:
            return tuple(sorted(input.items()))
        def str_to_freq_dict(input: str) -> dict(str, int):
            return collections.Counter(input)
        # We check all available anagramgroups, if not present, we make a new one for it
        for string in strs:
            freq_dict = str_to_freq_dict(string)
            canonical_form_dict = dict_to_canonical_form(freq_dict)
            if canonical_form_dict in anagrams:
                anagrams[canonical_form_dict].append(string)
            else:
                anagrams[canonical_form_dict] = [string]
        return [values for values in anagrams.values()]
