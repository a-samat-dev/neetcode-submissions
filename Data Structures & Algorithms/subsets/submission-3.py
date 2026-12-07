class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = [[]]

        def subsets(idx: int):
            if idx >= len(nums):
                return None

            for i in range(idx, len(nums)):
                result_copy = result.copy()

                for res in result_copy:
                    copy = res.copy()
                    copy.append(nums[i])
                    result.append(copy)

            return None

        subsets(0)

        return result