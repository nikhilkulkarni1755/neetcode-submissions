"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        start, end = [], []

        for i in intervals:
            start.append(i.start)
            end.append(i.end)

        start.sort()
        end.sort()

        s, e = 0, 0

        res = curr = 0

        while s < len(start) and e < len(end):
            if start[s] < end[e]:
                curr += 1
                s+=1
            else:
                curr -= 1
                e+=1

            res = max(res, curr)

        return res