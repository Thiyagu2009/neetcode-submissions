class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        set_window = set()
        L = 0 
        max_size = curr_size = 0
        for R in range(len(s)):
            while(s[R] in set_window):
                set_window.remove(s[L])
                L+=1
            max_size = max(R-L+1,max_size)
            set_window.add(s[R])
        return max_size
        