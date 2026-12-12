class Solution:
    def findCenter(self, ed: list[list[int]]) -> int:
        a, b = ed[0]
        c, d = ed[1]
        if a==c or a==d:
            return a
        else:
            return b