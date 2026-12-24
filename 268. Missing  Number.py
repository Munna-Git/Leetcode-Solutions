## Code

class Solution:
    def missing_number(self, nums: list[int]) -> int:
        expected = len(nums)
        count1 = 0
        count2 = 0

        for i in range(1, expected + 1):
            count1 += i

        for i in range(len(nums)):
            count2 += nums[i]

        real = count1 - count2
        return real

## Approach: Mathematical Sum

The array contains `n` distinct numbers from the range `[0, n]`, with exactly one number missing.

**Step 1:** Find `n` using `len(nums)`.

**Step 2:** Calculate the expected sum of all numbers from `0` to `n`.

**Step 3:** Calculate the actual sum of the elements in the array.

**Step 4:** Subtract the actual sum from the expected sum.

The difference is the missing number.

### Example

```python
nums = [3, 0, 1]

Expected numbers: 0, 1, 2, 3
Expected sum: 6

Actual sum: 3 + 0 + 1 = 4

Missing number = 6 - 4 = 2
```

## Mathematical Formula (Alternative)

Instead of using a loop to calculate the expected sum:

`Expected sum = n * (n + 1) // 2`

Then subtract the actual array sum.

## Complexity

- **Time:** O(n)
- **Space:** O(1)

## Key Takeaways

1. `len(nums)` gives us `n`, even when `n` itself is missing.
2. Don't confuse array indices (`i`) with array elements (`nums[i]`).
3. Mathematical properties can help solve array problems without sorting.
4. We don't need to find the maximum element.

**Remember:** Missing Number = Expected Sum − Actual Sum.
