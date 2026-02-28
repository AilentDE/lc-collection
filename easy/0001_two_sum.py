class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        collection: dict[int, int] = {}
        for i, num in enumerate(nums):
            if target - num in collection:
                return [collection[target - num], i]
            else:
                collection[num] = i
        return []


if __name__ == "__main__":
    solution = Solution()

    sol1 = solution.twoSum([2, 7, 11, 15], 9)
    assert sol1 == [0, 1]

    sol2 = solution.twoSum([3, 2, 4], 6)
    assert sol2 == [1, 2]

    sol3 = solution.twoSum([3, 3], 6)
    assert sol3 == [0, 1]
