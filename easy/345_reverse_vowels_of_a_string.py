class Solution:
    def reverseVowels(self, s: str) -> str:
        # Original solution
        # vowels = {}
        # for i, x in enumerate(s):
        #     if x.lower() in ("a", "e", "i", "o", "u"):
        #         vowels[i] = x

        # changing = list(vowels.items())
        # line_s = list(s)
        # for j, (index, _) in enumerate(changing):
        #     line_s[index] = changing[len(changing) - j - 1][1]
        # return "".join(line_s)

        # Better solution
        vowels = set("aeiouAEIOU")
        s_list = list(s)
        left, right = 0, len(s) - 1

        while left < right:
            if s_list[left] not in vowels:
                left += 1
            elif s_list[right] not in vowels:
                right -= 1
            else:
                s_list[left], s_list[right] = s_list[right], s_list[left]
                left += 1
                right -= 1
        return "".join(s_list)


if __name__ == "__main__":
    solution = Solution()
    assert solution.reverseVowels("hello") == "holle"
    assert solution.reverseVowels("IceCreAm") == "AceCreIm"
    assert solution.reverseVowels("leetcode") == "leotcede"
