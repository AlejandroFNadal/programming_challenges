class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        class AnagramGroup:
            def __init__(self):
                self.letters : dict[str, int] = {}
                self.members : List[str] = []
        anagrams: List[AnagramGroup] = []
        # We check all available anagramgroups, if not present, we make a new one for it
        for string in strs:
            found_ana_for_string = False
            for ana in anagrams:
                ana_valid = True
                letters = ana.letters.copy()
                for l in string:
                    if letters.get(l) is None:
                        # letter is not present, get out of loop
                        ana_valid = False
                        break
                    else:
                        if letters[l] > 0:
                            letters[l] = letters[l] - 1
                            if letters[l] == 0:
                                del letters[l]
                        else:
                            ana_valid = False
                            break
                if len(letters) == 0 and ana_valid:
                    # if we arrive here, the word is an anagram belonging to ana
                    # special case: the empty string creates an empty dict
                    if string == "" and ana.members[0] == "":
                        ana.members.append(string)
                        found_ana_for_string = True
                        break
                    elif string != "" and ana.members[0] != "":
                        ana.members.append(string)
                        found_ana_for_string = True
                        break
            if found_ana_for_string == False:
                # we create an ana for it
                letters = {}
                for l in string:
                    if letters.get(l) is None:
                        letters[l] = 1
                    else:
                        letters[l] += 1
                ana = AnagramGroup()
                ana.letters = letters
                ana.members = [string]
                anagrams.append(ana)
        return [ana.members for ana in anagrams]


