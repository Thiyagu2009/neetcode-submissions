class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # create set map
        set_map = {}
        for sub_str in strs:
            sorted_sub_str = "".join(sorted(sub_str))
            if str(sorted_sub_str) in set_map:
                set_map[sorted_sub_str].append(sub_str)
            else:
                set_map[sorted_sub_str] = [sub_str]
        #print(set_map)
        return list(set_map.values())
        