"""
Above Average and Threshold — Level 3

Given a list of integer scores (all >= 0) and a threshold, return how many scores
are BOTH strictly above the list average AND strictly above the threshold.
A score equal to the average does not qualify — it must be strictly greater.

You will need two passes over the list:
  Pass 1: compute the average (sum all scores, divide by count)
  Pass 2: count scores that satisfy both conditions

Examples:
  above_average_and_threshold([60, 70, 80, 90], 75) → 2
    # average = 75.0; scores strictly above 75.0 AND strictly above 75: 80, 90
  above_average_and_threshold([50, 50, 100], 60)    → 1
    # average = 66.67; scores strictly above 66.67 AND strictly above 60: only 100
  above_average_and_threshold([100], 50)            → 0
    # average = 100.0; no score is strictly above 100.0

Constraints:
  - len(scores) >= 1
  - All scores are >= 0
  - threshold is a non-negative integer
  - Expected complexity: O(n) — two sequential single passes, not nested
"""

def above_average_and_threshold(scores: list[int], threshold: int) -> int:
    # your solution here
    count_success = 0

    average_threshold = sum(scores) / len(scores)
    # print(threshold_index)    
    # print(average_threshold)

    for s in scores:
        if (s > average_threshold) and (s > threshold):
            count_success += 1
          
    return count_success    
          
      
# --- tests ---
if above_average_and_threshold([60, 70, 80, 90], 75) == 2:
    print('1. success')
else:
    print('1. failure')

if above_average_and_threshold([50, 50, 100], 60) == 1:
    print('2. success')
else:
    print('2. failure')

if above_average_and_threshold([100], 50) == 0:  # edge case: single element equals its own average
    print('3. success')
else:
    print('3. failure')

