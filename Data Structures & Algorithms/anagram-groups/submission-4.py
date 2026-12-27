class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict = {}
        for s in strs: 
            list = [0]*26
            for ch in s : 
                list[ord(ch) - 97] = list[ord(ch) - 97] + 1

            st = ""
            for i in range(len(list)) : 
                if list[i] >0: 
                    st = st + chr(i+97)*list[i]
            dict[st] = dict.get(st,[]) + [s]
        
        output = []
        for values in dict.values():
            output.append(values)
        return output

                