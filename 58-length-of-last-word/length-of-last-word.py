class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        last_word = s.split()[-1]
        for i in s:
            if i != " ":
                return len(last_word)
        