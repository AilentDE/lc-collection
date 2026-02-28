from math import gcd


class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        # Original solution
        # tar_string = str1 if len(str1) < len(str2) else str2
        # x = ""
        # for i in range(len(tar_string)):
        #     current_x = tar_string[: i + 1]
        #     if str1.replace(current_x, "") == "" and str2.replace(current_x, "") == "":
        #         x = current_x
        # return x

        # Better solution
        if str1 + str2 != str2 + str1:
            return ""
        max_length = gcd(len(str1), len(str2))
        return str1[:max_length]


if __name__ == "__main__":
    solution = Solution()
    assert solution.gcdOfStrings("ABCABC", "ABC") == "ABC"
    assert solution.gcdOfStrings("ABABAB", "ABAB") == "AB"
    assert solution.gcdOfStrings("LEET", "CODE") == ""
    assert solution.gcdOfStrings("AAAAAB", "AAA") == ""
