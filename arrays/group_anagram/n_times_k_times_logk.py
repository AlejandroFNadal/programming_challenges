class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams: dict[str, list[str]]= {} 
        def dict_to_canonical_form(input: dict) -> str:
            output = []
            keys = list(input.keys())
            keys.sort()
            for letter in keys:
                amount = input[letter]
                if amount > 0:
                    output.append(letter)
                    output.append(str(amount))
            return str(output)
        def str_to_freq_dict(input: str) -> dict[str, int]:
            letters = {}
            for l in input:
                if letters.get(l) is None:
                    letters[l] = 1
                else:
                    letters[l] += 1
            return letters
        # We check all available anagramgroups, if not present, we make a new one for it
        for string in strs:
            freq_dict = str_to_freq_dict(string)
            canonical_form_dict = dict_to_canonical_form(freq_dict)
            if canonical_form_dict in anagrams:
                anagrams[canonical_form_dict].append(string)
            else:
                anagrams[canonical_form_dict] = [string]
        return [values for canonical_form, values in anagrams.items()]


