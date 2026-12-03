class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        res = []
        # ১. প্রথমে অ্যারে সর্ট করা
        nums.sort()

        for i, a in enumerate(nums):
            # ২. প্রথম সংখ্যাটি যদি আগের সংখ্যার সমান হয়, স্কিপ করব (ডুপ্লিকেট এড়াতে)
            if i > 0 and a == nums[i - 1]:
                continue

            # ৩. বাকি অংশে Two Pointers চালানো
            left, right = i + 1, len(nums) - 1
            while left < right:
                three_sum = a + nums[left] + nums[right]

                if three_sum > 0:
                    right -= 1
                elif three_sum < 0:
                    left += 1
                else:
                    res.append([a, nums[left], nums[right]])
                    left += 1
                    # ৪. left পয়েন্টারেও ডুপ্লিকেট থাকলে পার হয়ে যাওয়া
                    while nums[left] == nums[left - 1] and left < right:
                        left += 1

        return res