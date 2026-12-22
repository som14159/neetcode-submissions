class Solution:
    def encode(self, strs: List[str]) -> str:
        return "".join(f"{len(s)}-{s}" for s in strs)

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        while i < len(s):
            next_hyphen = s.find("-", i)
            len_a = int(s[i:next_hyphen])
            result.append(s[next_hyphen + 1 : next_hyphen + len_a + 1])
            i = next_hyphen + len_a + 1
        return result
