
class Solution:
    def groupAnagrams(self, strs):
        groups = {}

        for word in strs:
            # Sort letters to create a common key
            key = ''.join(sorted(word))

            if key not in groups:
                groups[key] = []

            groups[key].append(word)

        return list(groups.values())


# Create object
obj = Solution()

print(obj.groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
print(obj.groupAnagrams([""]))
print(obj.groupAnagrams(["a"]))
