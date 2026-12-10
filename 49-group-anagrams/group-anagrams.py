class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        list1=[]
        from collections import defaultdict
        big=defaultdict(list)
        for word in strs:
            freq=defaultdict(int)
            for char in word:
                freq[char]+=1
            key=tuple(sorted(freq.items()))
            big[key].append(word)
        for x in big.items():
            list1.append(x[1])
        return list1


        