# Sample solution for Two Sum problem
# Input format: space-separated numbers on first line, target on second line
# Output format: space-separated indices

nums = list(map(int, input().split()))
target = int(input())

# Two Sum solution
num_map = {}
for i, num in enumerate(nums):
    complement = target - num
    if complement in num_map:
        print(num_map[complement], i)
        break
    num_map[num] = i
