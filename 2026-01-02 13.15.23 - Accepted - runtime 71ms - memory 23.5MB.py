class Solution:
    def maxScoreSightseeingPair(self, values: List[int]) -> int:
        # Score = values[i] + values[j] + i - j
        #       = (values[i] + i) + (values[j] - j)
        # Keep track of max (values[i] + i) seen so far
        
        max_left = values[0] + 0  # max of values[i] + i
        max_score = 0
        
        for j in range(1, len(values)):
            # Current pair score with best i seen so far
            max_score = max(max_score, max_left + values[j] - j)
            # Update max_left for future j
            max_left = max(max_left, values[j] + j)
        
        return max_score