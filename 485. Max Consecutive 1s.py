### LeetCode 485 – Max Consecutive Ones

class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        count = 0
        max_count = 0

        for num in nums:
            if num == 1:
                count += 1
                if count > max_c:
                    max_count = count
            else:
                count = 0

        return max_count
```

### Explanation

We use a single traversal and maintain two variables:

- `count`: Tracks the current consecutive sequence of ones.
- `max_count`: Stores the maximum consecutive ones found so far.

**How it works:**

1. If the current element is `1`, increment `count`.
2. Compare `count` with `max_count` and update the maximum if necessary.
3. If the current element is `0`, reset `count` to `0` because the consecutive sequence has ended.
4. Return `max_count` after traversing the array.

### Complexity

- **Time:** O(n) — one traversal.
- **Space:** O(1) — only two variables.

### Key takeaway

We don't need two pointers because we're simply counting consecutive elements.

A single loop with a current counter and a maximum counter is sufficient.

**Pattern:** Array Traversal + Running Count + Maximum Tracking.
