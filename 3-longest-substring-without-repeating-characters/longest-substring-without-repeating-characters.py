class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """

        charSet = set()
        left = 0
        maxLength = 0

        for right in range(len(s)):

            # Remove characters until duplicate is removed
            while s[right] in charSet:
                charSet.remove(s[left])
                left += 1

            # Add current character
            charSet.add(s[right])

            # Update maximum length
            maxLength = max(maxLength, right - left + 1)

        return maxLength