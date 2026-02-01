class Solution:
    def reverseWords(self, s: str) -> str:
        # return " ".join(
        #     list(filter(lambda x: x.strip() != "", s.strip().split()[::-1]))
        # )
        return " ".join(s.split()[::-1])


if __name__ == "__main__":
    solution = Solution()
    assert solution.reverseWords("the sky is blue") == "blue is sky the"
    assert solution.reverseWords("  hello world  ") == "world hello"
    assert solution.reverseWords("a good   example") == "example good a"
