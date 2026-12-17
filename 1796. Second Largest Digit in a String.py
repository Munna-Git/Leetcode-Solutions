
class Solution:
    def secondHighest(self, s: str) -> int:
        largest = -1
        second = -1

        for i in s:
            if i.isdigit():
                digit = int(i)

                if digit > largest:
                    second = largest
                    largest = digit

                elif digit < largest and digit > second:
                    second = digit

        return second


Core idea:

We don't need to sort the digits or store all of them. We can find the second-largest distinct digit in a single traversal by maintaining two variables:

- `largest = -1`
- `second = -1`

Why does this work?

As we traverse the string:

1. If the character is a digit, convert it into an integer.
2. If the digit is greater than `largest`:
   - Move the current `largest` into `second`.
   - Update `largest` with the new digit.
3. Otherwise, if the digit is smaller than `largest` but greater than `second`:
   - Update `second`.
4. Ignore duplicates and non-digit characters.

### Example

Input: "dfa12321afd"

Digits encountered: `1, 2, 3, 2, 1`

Final values:
- `largest = 3`
- `second = 2`

Output: `2`

### Complexity Analysis

- **Time Complexity: O(n)** — We traverse the string once.
- **Space Complexity: O(1)** — We only maintain two variables. We don't need an additional list.

### Key Takeaway to Remember

Whenever a new largest value is encountered, the previous largest automatically becomes the second largest.

**Pattern:** Maintain two variables and update them while traversing the input once.
