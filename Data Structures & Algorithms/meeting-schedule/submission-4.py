"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        start, end = [], []

        for i in intervals:
            start.append(i.start)
            end.append(i.end)

            start.sort()
            end.sort()

        for i in range(1, len(start)):
            if start[i] < end[i-1]:
                return False
        return True