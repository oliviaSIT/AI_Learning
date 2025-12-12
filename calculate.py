# import sys

# def calculate(nums):
#     min_num = sys.maxsize
#     max_num = -sys.maxsize - 1
#     length = len(nums)
#     avg = 0.0

#     for n in nums:
#         max_num = max(max_num, n)
#         min_num = min(min_num, n)
#         avg += n / length
    
#     return [max_num, min_num, avg]

# def calculate(nums):
#     max_num = float('-inf')
#     min_num = float('inf')
#     total = 0

#     for n in nums:
#         max_num = max(max_num, n)
#         min_num = min(min_num, n)
#         total += n

#     return [max_num, min_num, total / len(nums)]

def calculate(nums):
    return [max(nums), min(nums), sum(nums) / len(nums)]

print(calculate([3, 8, 1, 5, 10]))
