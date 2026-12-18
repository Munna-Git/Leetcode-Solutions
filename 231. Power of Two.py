
def is_power_of_two(n):
    if n <= 0:
        return False

    num = 1

    while n >= num:
        num = num * 2

        if num == n:
            return True

    return False

### Explanation – Why did we solve it this way?

A power of two is a number obtained by repeatedly multiplying 2 by itself.

For example: `1, 2, 4, 8, 16, 32, 64...`

**Our approach:**
1. First, handle `n <= 0` because powers of two are always positive.
2. Start with `num = 1` because 1 is 2⁰.
3. Keep multiplying `num` by 2.
4. After each multiplication, check whether `num == n`.
5. If equal, return `True`.
6. If `num` crosses `n`, the loop stops and we return `False`.

### Complexity
- **Time:** O(log n) – We double the number in every iteration.
- **Space:** O(1) – We only use one extra variable.

### Remember

We use a `while` loop because we don't know beforehand how many multiplications are required.

**Key idea:** Keep doubling until you either reach the target or cross it.
