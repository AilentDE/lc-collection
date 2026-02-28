class Solution:
    def compress(self, chars: list[str]) -> int:
        write_idex = 0  # 寫入位置
        i = 0

        while i < len(chars):
            char = chars[i]
            count = 0
            while i < len(chars) and chars[i] == char:
                count += 1
                i += 1

            chars[write_idex] = char
            write_idex += 1
            if count > 1:
                for digit in str(count):
                    chars[write_idex] = digit
                    write_idex += 1

        return write_idex


if __name__ == "__main__":
    solution = Solution()
    assert solution.compress(["a", "a", "b", "b", "c", "c", "c"]) == 6
    assert solution.compress(["a"]) == 1
    assert (
        solution.compress(
            ["a", "b", "b", "b", "b", "b", "b", "b", "b", "b", "b", "b", "b"]
        )
        == 4
    )
