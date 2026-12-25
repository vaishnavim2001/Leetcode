class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        max_wealth = 0
        for i in accounts:
            total = sum(i)
            max_wealth = max(max_wealth, total)
        return max_wealth

        
        