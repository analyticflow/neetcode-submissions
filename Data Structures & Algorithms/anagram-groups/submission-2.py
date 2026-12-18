class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # t = defaultdict(list)
        # for i in strs:
        #     key = tuple(sorted(i))
        #     t[key].append(i)
        # return list(t.values())
        # strs = ["act", "pots", "tops", "cat", "stop", "hat"]

        d = {}

        for word in strs:
            key = "".join(sorted(word))

            if key not in d:
                d[key] = []

            d[key].append(word)

        return (list(d.values()))