# LeetCode 7 – Reverse Integer

### Approach: Mathematical Digit Extraction

**Core idea:**
Extract the last digit of the original number one by one and use it to construct the reversed number.

### 1. Two important operations

- `x % 10` → Extracts the last digit.
- `x // 10` → Removes the last digit.

Example:
```python
x = 1234

x % 10   # 4
x // 10  # 123
```

### 2. Why do we multiply reverse_num by 10?

Suppose:
```python
reverse_num = 3
digit = 2
```

We want to construct `32`.

- `3 * 10 = 30` (shifts 3 to the tens place).
- `30 + 2 = 32` (adds 2 to the ones place).

Therefore:

```python
reverse_num = reverse_num * 10 + digit
```

This shifts existing digits one position to the left and adds the newly extracted digit.

### 3. Handling negative numbers

We separate the sign before reversing.

```python
sign = -1 if x < 0 else 1
x = abs(x)
```

After reversing, restore the original sign:

```python
reverse_num * sign
```

### 4. Complete solution

```python
class Solution:
    def reverse_int(self, x: int) -> int:
        sign = -1 if x < 0 else 1
        x = abs(x)

        reverse_num = 0

        while x:
            digit = x % 10
            reverse_num = reverse_num * 10 + digit
            x = x // 10

        reverse_num = reverse_num * sign

        if reverse_num < -2**31 or reverse_num > 2**31 - 1:
            return 0

        return reverse_num
```

### 5. Complexity Analysis

- **Time Complexity: O(log n)** – We process each digit once. An n-digit number requires n iterations.
- **Space Complexity: O(1)** – We use a constant number of variables.

### 6. Key Takeaways

1. `% 10` extracts the last digit.
2. `// 10` removes the last digit.
3. Multiplying by 10 shifts existing digits to the left.
4. Adding the extracted digit places it in the ones position.
5. Preserve the original sign when handling negative numbers.
6. Always check the 32-bit integer overflow condition.

**Remember:** We aren't reversing a number directly. We're extracting its digits and constructing a new number in reverse order.
