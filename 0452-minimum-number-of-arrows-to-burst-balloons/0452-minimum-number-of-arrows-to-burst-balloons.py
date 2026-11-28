class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        n = len(points)
        points.sort(key = lambda x: x[1])

        c = 1
        fr = points[0][1]
        for i in range(1,n):
            if points[i][0] > fr:
                c+=1

                fr = points[i][1]


        return c
