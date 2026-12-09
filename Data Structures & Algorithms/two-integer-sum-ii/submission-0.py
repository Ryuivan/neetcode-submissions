class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers) - 1
        result = -1

        while left < right: 
            result = numbers[left] + numbers[right]

            if target < result:
                right -= 1
            elif target > result:
                left += 1
            elif result == target:
                return [left + 1, right + 1]