class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        if nums ==0:
            return 0
        left = 0
        for right in range(len(nums)):
            if nums[right] != val:
                nums[left] =  nums[right]
                left +=1
        return left


Approach:
- left tracks the next available position to write a valid element.
- right traverses every element.
- If nums[right] == val, skip it.
- If nums[right] != val, copy it to nums[left] and increment left.
- Continue until the array is traversed.


Important concept:

left represents the next available position, which is also the count of valid elements written.

Therefore:
k = left


Complexity:
- Time: O(n)
- Space: O(1)
