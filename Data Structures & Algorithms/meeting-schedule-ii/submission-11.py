"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key=lambda x : x.start)
        min_heap = [] # return time
        
        for meeting in intervals:
            if min_heap and min_heap[0] <= meeting.start:
                prev_end = heapq.heappop(min_heap)
            prev_end = meeting.end

            heapq.heappush(min_heap, (prev_end))
        
        return len(min_heap)
