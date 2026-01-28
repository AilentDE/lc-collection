class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        result = []
        for x, y in zip(word1, word2):
            result.append(x + y)

        result.append(word1[len(word2) :])
        result.append(word2[len(word1) :])

        return "".join(result)


if __name__ == "__main__":
    solution = Solution()
    assert solution.mergeAlternately("abc", "pqr") == "apbqcr"
    assert solution.mergeAlternately("ab", "pqrs") == "apbqrs"
    assert solution.mergeAlternately("abcd", "pq") == "apbqcd"
