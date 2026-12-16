import numpy as np

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        a = np.asarray(nums, dtype=np.int64)
        idx = np.arange(n, dtype=np.int64)

        # Forward non-decreasing step mask: True where a[i-1] <= a[i]
        fwd_step = np.empty(n, dtype=bool)
        fwd_step[0] = False
        fwd_step[1:] = a[:-1] <= a[1:]

        # Last reset index for each position; run length = idx - last_reset + 1
        fwd_reset = np.maximum.accumulate(np.where(~fwd_step, idx, 0))
        L = idx - fwd_reset + 1

        # Backward non-decreasing step mask: True where a[i] <= a[i+1]
        bwd_step = np.empty(n, dtype=bool)
        bwd_step[-1] = False
        bwd_step[:-1] = a[:-1] <= a[1:]

        # Next reset index from the right; run length = next_reset - idx + 1
        rev_idx = idx[::-1]
        bwd_reset = np.minimum.accumulate(np.where(~bwd_step[::-1], rev_idx, n - 1))[::-1]
        R = bwd_reset - idx + 1

        # Pad boundary values and flanking run lengths
        inf = np.iinfo(np.int64).max
        pad_a = np.concatenate(([-inf], a, [inf]))
        pad_L = np.concatenate(([0], L, [0]))
        pad_R = np.concatenate(([0], R, [0]))

        bridgeable = pad_a[:-2] <= pad_a[2:]
        spliced = np.where(
            bridgeable,
            pad_L[:-2] + 1 + pad_R[2:],
            np.maximum(pad_L[:-2], pad_R[2:]) + 1,
        )

        return int(max(L.max(), spliced.max()))
