nums = [2,1,-1]

# Python function to find the pivot index in an array

def pivot_index(nums):
    total_sum = sum(nums)
    left_sum = 0

    for i in range(len(nums)):
        if left_sum == (total_sum - left_sum - nums[i]):
            return i
        left_sum += nums[i]
    return -1

print(pivot_index(nums))

def pivot(nums):
    for i in range(len(nums)):
        if sum(nums[:i]) == sum(nums[i+1:]):
            return i
    return -1

print(pivot(nums))

# Ruby function to find the pivot index in an array

def pivot_index(nums)
    total_sum = nums.sum
    left_sum = 0

    nums.each_with_index do |num, i|
        if left_sum == (total_sum - left_sum - num)
            return i
        end
        left_sum += num
    end
    return -1
end
