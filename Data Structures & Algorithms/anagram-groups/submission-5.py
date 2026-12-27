class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict = {}
        for s in strs : 
            key = "".join(sorted(s))
            dict.setdefault(key,[]).append(s)
        
        output = []
        for values in dict.values():
            output.append(values)
        return output

                