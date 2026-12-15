class Solution:
    def find_maximum(self, nums: list[int]) -> int:
        max = nums[0]

        for n in nums:
            if n> max:
                max = n
        return max

n = Solution()
n1 = n.find_maximum([42])
print(n1)
