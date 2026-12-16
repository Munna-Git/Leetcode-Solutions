class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        left = 0
        right = 1
        max_val = 0

        while right <= len(prices) - 1:
            if prices[left] >  prices[right]:
                left = right
                right +=1
            else:
                profit = prices[right] - prices[left]
                if profit > max_val:
                    max_val = profit
                right +=1
        return max_val




Intuition (Why this approach?)
We use two pointers to find the maximum profit.
- left represents the day we buy the stock.
- right represents the day we sell the stock.
- max_val stores the maximum profit found so far.
We traverse the array from left to right because we must buy before selling.

The key observation:

We want to buy at the lowest possible price and sell at a higher price.
1. If prices[right] < prices[left], we have found a cheaper buying opportunity. So, update left = right.
2. Otherwise, calculate the potential profit (prices[right] - prices[left]) and update max_val if the profit is higher.
3. Move right forward to explore the next selling opportunity.
Why don't we update left when we find a higher selling price?

Because the previous buying price is still cheaper. We want to retain that buying opportunity for future selling days.
Complexity
- Time: O(n) – We traverse the array once.
- Space: O(1) – We use only a constant number of variables.
