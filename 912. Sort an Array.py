Don't worry. Merge Sort is a little difficult initially, especially because it combines recursion and two pointers. Revisit this note after a couple of days.

# LeetCode 912 – Sort an Array (Merge Sort)

## 1. Code

class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:

        # Base condition
        if len(nums) <= 1:
            return nums

        # Divide the array into two halves
        mid = len(nums) // 2

        left = self.sortArray(nums[:mid])
        right = self.sortArray(nums[mid:])

        # Merge the two sorted halves
        result = []
        i = 0
        j = 0

        while i < len(left) and j < len(right):

            if left[i] < right[j]:
                result.append(left[i])
                i += 1

            else:
                result.append(right[j])
                j += 1

        # Add remaining elements
        result.extend(left[i:])
        result.extend(right[j:])

        return result

## 2. Explanation – Why do we use Merge Sort?

Merge Sort follows three steps:

**Divide → Sort → Merge**

Instead of trying to sort the entire array at once, we repeatedly divide it into smaller arrays, sort those smaller arrays and merge them back together.

### Step 1: Base condition

```python
if len(nums) <= 1:
    return nums
```

An array containing zero or one element is already sorted.

This is the stopping condition for recursion.

### Step 2: Divide the array

```python
mid = len(nums) // 2

left = self.sortArray(nums[:mid])
right = self.sortArray(nums[mid:])
```

We divide the array into two halves.

We recursively call the same function on both halves until every subarray contains only one element.

**Why?** Because sorting smaller arrays is easier, and a single-element array is already sorted.

### Step 3: Prepare for merging

```python
result = []
i = 0
j = 0
```

We create:
- `result`: Stores the final merged array.
- `i`: Tracks elements in the left array.
- `j`: Tracks elements in the right array.

### Step 4: Compare and merge

```python
while i < len(left) and j < len(right):

    if left[i] < right[j]:
        result.append(left[i])
        i += 1

    else:
        result.append(right[j])
        j += 1
```

**Why do we use two pointers?**

Both arrays are already sorted.

Therefore, we only need to compare their current elements and pick the smaller one.

We append the smaller element to `result` and move its corresponding pointer forward.

We repeat until one of the arrays is exhausted.

### Step 5: Add remaining elements

```python
result.extend(left[i:])
result.extend(right[j:])
```

**Why is this necessary?**

The `while` loop stops as soon as either array is exhausted.

However, the other array might still contain elements.

Since both arrays are already sorted, their remaining elements can simply be appended.

We don't need to compare them again.

### Step 6: Return the result

```python
return result
```

We return the merged sorted array.

The returned array goes back to the previous recursive function call, where it gets merged with the other half.

Eventually, we get the completely sorted array.

---

## 3. Dry Run

Input:

```python
nums = [5, 2, 3, 1, 4]
```

**Division:**

```text
             [5, 2, 3, 1, 4]
               /         \
          [5, 2]         [3, 1, 4]
          /   \           /    \
        [5]   [2]       [3]   [1, 4]
                              /   \
                            [1]   [4]
```

**Merging:**

```text
[5] + [2]          = [2, 5]

[1] + [4]          = [1, 4]

[3] + [1, 4]       = [1, 3, 4]

[2, 5] + [1, 3, 4] = [1, 2, 3, 4, 5]
```

Final output:

```python
[1, 2, 3, 4, 5]
```

---

## 4. Complexity Analysis

| Complexity | Value | Reason |
|---|---|---|
| Time | O(n log n) | Log n division levels, with n elements processed per level. |
| Space | O(n) | Additional arrays are created during merging. |

---

## 5. Remember These Key Points

When revisiting this problem, remember:

1. **Divide:** Keep splitting the array into two halves using recursion.
2. **Base case:** A single-element array is already sorted.
3. **Merge:** Use two pointers to compare elements from the two sorted halves.
4. **Remaining elements:** Append whatever is left after one array is exhausted.
5. **Return:** Keep merging until you get the complete sorted array.

### Connection to LeetCode 88

Remember the Merge Sorted Array problem you solved earlier?

The merging logic is essentially the same!

The important new concept in LeetCode 912 is **recursion to divide the original array into smaller sorted arrays.**

---
