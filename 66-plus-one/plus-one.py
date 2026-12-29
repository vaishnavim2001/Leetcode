class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        result = int("".join(map(str,digits)))
        result += 1
        digits = [int(d) for d in str(result)]
        return digits

            
        