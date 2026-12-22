class Solution:
    def encode(self, strs: List[str]) -> str:
        result = ""
        for i in strs:
            result += str(len(i)) + "-" + i
        return result

    def decode(self, s: str) -> List[str]:
        result=[]
        i=0 
        while i<len(s):
            next_hyphen = s[i:].find("-") + i
            len_a = int(s[i:next_hyphen])
            result.append(s[next_hyphen + 1:next_hyphen +len_a + 1])
            i = next_hyphen + len_a + 1
        return result
