
class Solution:
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False

        return sorted(s) == sorted(t)


# Test cases
obj = Solution()

print(obj.isAnagram("anagram", "nagaram"))
print(obj.isAnagram("rat", "car"))
print(obj.isAnagram("listen", "silent"))
