"""
Count Pairs — Level 2

Given a list of integers and a target value, count the number of pairs (i, j)
where i < j and nums[i] + nums[j] == target. An element cannot pair with itself
(each pair must use two different indices).

Examples:
  count_pairs([1, 2, 3, 4], 5) → 2   # pairs: (1,4) and (2,3)
  count_pairs([0, 0, 0], 0)    → 3   # pairs: (0,0), (0,0), (0,0) at indices (0,1),(0,2),(1,2)
  count_pairs([], 5)           → 0   # empty list has no pairs

Constraints:
  - len(nums) may be up to 500
  - Elements can be negative or zero
  - Expected complexity: O(n²) — enumerate all pairs with nested loops
"""


def count_pairs(nums: list[int], target: int) -> int:
    # your solution here
    count_pairs = 0 
    len_list = len(nums)
    
    for i in range(len_list - 1):
        for j in range(i+1, len_list):
            print(nums[i], nums[j])
            if nums[i] + nums[j] == target:
                count_pairs += 1
                
    return count_pairs


# --- tests ---
if count_pairs([1, 2, 3, 4], 5) == 2:
    print('1. success')
else:
    print('1. failure')

if count_pairs([0, 0, 0], 0) == 3:
    print('2. success')
else:
    print('2. failure')

if count_pairs([], 5) == 0:  # edge case: empty list
    print('3. success')
else:
    print('3. failure')

