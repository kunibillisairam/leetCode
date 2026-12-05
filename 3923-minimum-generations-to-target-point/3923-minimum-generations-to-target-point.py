
class Solution:
    def minGenerations(self, points: List[List[int]], target: List[int]) -> int:
        tgt = tuple(target)
        known = set(tuple(p) for p in points)
        if tgt in known:
            return 0

        k = 0
        while True:
            k += 1
            pts = list(known)
            new = set()
            n = len(pts)
            for i in range(n):
                a = pts[i]
                for j in range(i + 1, n):
                    b = pts[j]
                    c = ((a[0] + b[0]) // 2,
                         (a[1] + b[1]) // 2,
                         (a[2] + b[2]) // 2)
                    if c not in known:
                        new.add(c)
            if not new:
                return -1
            if tgt in new:
                return k
            known |= new