class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        vals = sorted(set(nums))
        total_subarrays = n * (n + 1) // 2
        area = 0

        for k in range(len(vals) - 1):
            v = vals[k]
            width = vals[k + 1] - v

            non_straddling = 0
            run_len = 0
            prev_state = 0 if nums[0] <= v else 1

            for x in nums:
                state = 0 if x <= v else 1
                if state == prev_state:
                    run_len += 1
                else:
                    non_straddling += run_len * (run_len + 1) // 2
                    run_len = 1
                    prev_state = state

            non_straddling += run_len * (run_len + 1) // 2
            area += (total_subarrays - non_straddling) * width

        return area
