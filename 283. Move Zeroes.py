### LeetCode 283 — Move Zeroes

class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        left = 0

        for right in range(len(nums)):
            if nums[right] != 0:
                nums[left], nums[right] = nums[right], nums[left]
                left += 1

### Explanation — Why does this work?

We use two pointers:

- `left`: Tracks the position where the next non-zero element should be placed.
- `right`: Traverses the entire array to find non-zero elements.

Whenever `right` finds a non-zero element:
1. Swap `nums[left]` with `nums[right]`.
2. Increment `left` because we've placed a non-zero element in its correct position.

By the end, all non-zero elements are moved to the beginning, maintaining their original order, and all zeroes are pushed to the end.

### Example

Input:
```python
[0, 1, 0, 3, 12]
```

Output:
```python
[1, 3, 12, 0, 0]
```

### Complexity

- **Time:** O(n) — Only one traversal.
- **Space:** O(1) — Modifies the original array without creating another array.

### Key takeaway

Remember:

- `right` searches for non-zero elements.
- `left` tells us where to place the next non-zero element.
- We swap instead of shifting elements, keeping the solution in-place.

**Pattern to remember:** Two Pointers + In-place Array Modification.
