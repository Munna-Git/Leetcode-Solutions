
class Solution:
    def remove_duplicates(self, nums: list[int]) -> int:
        if len(nums) == 0:
            return 0

        left = 0
        right = 1

        while right <= len(nums) - 1:
            if nums[left] == nums[right]:
                right += 1
            else:
                left += 1
                nums[left] = nums[right]
                right += 1

        return left + 1
      
### Explanation – Why does this work?

Since the array is sorted, all duplicate elements appear next to each other.

We use two pointers:

- **Left:** Tracks the position of the last unique element.
- **Right:** Searches for the next unique element.

**Logic:**

1. If `nums[left] == nums[right]`, we have a duplicate. Move `right` forward.
2. If they are different, we have found a new unique element.
3. Move `left` forward and copy the new unique element into `nums[left]`.
4. Continue until `right` reaches the end.
5. Return `left + 1` because array indices start at zero, and we need the count of unique elements.

### Example

Input:
```python
nums = [1, 1, 2, 2, 3]
```

After processing:
```python
nums = [1, 2, 3, 2, 3]
```

Return:
```python
3
```

Only the first `3` elements matter.

### Complexity

- **Time:** O(n) – Single traversal of the array.
- **Space:** O(1) – In-place modification; no extra array.

### Key Takeaway

Because the array is sorted, duplicates are adjacent.

We can use two pointers to identify unique elements and overwrite duplicates without creating another array.

**Remember:** Left maintains the unique elements; right searches for the next unique element.
