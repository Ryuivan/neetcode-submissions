class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        sorted_nums = sorted(nums)
        longest_streak = 1
        current_streak = 1

        for i in range(1, len(sorted_nums)):
            # Lewati jika angka sama (duplikat)
            if sorted_nums[i] == sorted_nums[i - 1]:
                continue
            # Tambah hitungan jika berurutan
            elif sorted_nums[i] == sorted_nums[i - 1] + 1:
                current_streak += 1
            # Reset jika urutan terputus
            else:
                longest_streak = max(longest_streak, current_streak)
                current_streak = 1

        return max(longest_streak, current_streak)
