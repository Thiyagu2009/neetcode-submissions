class Solution:
    def isValid(self, s: str) -> bool:
        closing_map = {")":"(","}":"{","]":"["}
        keys = closing_map.keys()
        stack=[]
        for para in s:
            #print(para)
            if para not in keys:
                stack.append(para)
            elif para in keys and len(stack)==0:
                return False
            elif (stack[-1]!=closing_map[para]):
                return False
            else:
                stack.pop()
        return True if len(stack)==0 else False


        