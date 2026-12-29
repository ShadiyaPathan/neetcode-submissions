from typing import List


class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def dfs(i: int, cur: List[int], total: int) -> None:
            if total == target:
                res.append(cur.copy())
                return
            if i >= len(nums) or total > target:
                return

            # Decision 1: include nums[i] (stay at i to allow reuse)
            cur.append(nums[i])
            dfs(i, cur, total + nums[i])

            # Decision 2: skip nums[i] (move to i + 1 to avoid duplicates)
            cur.pop()
            dfs(i + 1, cur, total)

        dfs(0, [], 0)
        return res