class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        if len(s) == 1:
            return 1

        longest: int = 0
        start: int = 0
        end: int = 1
        while end != len(s):
            back: int = end - 1
            while start - 1 != back:
                if s[back] == s[end]:
                    break
                back -= 1
            if start - 1 == back:
                if end - back > longest:
                    longest = end - back
            else:
                if back == end - 1:
                    if longest == 0:
                        longest = 1
                start = back + 1
            end += 1
        return longest


print()
print(f"{Solution().lengthOfLongestSubstring("a")=}")
print(f"{Solution().lengthOfLongestSubstring("aa")=}")
print(f"{Solution().lengthOfLongestSubstring("au")=}")
print(f"{Solution().lengthOfLongestSubstring("aba")=}")
print(f"{Solution().lengthOfLongestSubstring("cdd")=}")
print(f"{Solution().lengthOfLongestSubstring("bbbb")=}")
print(f"{Solution().lengthOfLongestSubstring("abca")=}")
print(f"{Solution().lengthOfLongestSubstring("abcabc")=}")
print(f"{Solution().lengthOfLongestSubstring("abcabcb")=}")
print(f"{Solution().lengthOfLongestSubstring("abcabcbb")=}")
print(f"{Solution().lengthOfLongestSubstring("abcabcd")=}")
print(f"{Solution().lengthOfLongestSubstring("pwwkew")=}")
print(f"{Solution().lengthOfLongestSubstring("bwf")=}")
