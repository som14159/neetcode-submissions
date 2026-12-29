class Solution:
    def is_ascii_alnum(self, c):
        return ("a" <= c.lower() <= "z") or ("0" <= c <= "9")

    def isPalindrome(self, s: str) -> bool:
        n = len(s)
        i, j = 0, n - 1
        while i < j:
            if not self.is_ascii_alnum(s[i]):
                i += 1
                continue
            if not self.is_ascii_alnum(s[j]):
                j -= 1
                continue
            if s[i].lower() != s[j].lower():
                return False
            i += 1
            j -= 1
        return True
