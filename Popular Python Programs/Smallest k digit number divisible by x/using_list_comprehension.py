X, K = 83, 5
nums = [i for i in range(10 ** (K - 1), 10 ** K) if i % X == 0]
print(nums[0])