nums = [-1,2,1,-4]
target = 1

# Python function to find the three sum closest in an array

def three_sum_closest(nums, target):
    nums.sort()
    closer_sum = nums[0] + nums[1] + nums[2]

    for i in range(len(nums) - 2):

        left = i + 1
        right = len(nums) - 1

        while left < right:

            current_sum = nums[i] + nums[left] + nums[right]

            if abs(current_sum - target) < abs(closer_sum - target):
                closer_sum = current_sum

            if current_sum > target:
                right -=1
            elif current_sum < target:
                left +=1
            else:
                return current_sum
    return closer_sum

ans = three_sum_closest(nums, target)
print(ans)

# Python brute force

def three_sum_closest_brute_force(nums, target):
    closest = nums[0] + nums[1] + nums[2]
        n = len(nums)

        for i in range(n - 2):
            for j in range(i + 1, n - 1):
                for k in range(j + 1, n):
                    total = nums[i] + nums[j] + nums[k]

                    if abs(target - total) < abs(target - closest):
                        closest = total

        return closest

# Ruby function to find the three sum closest in an array

def three_sum_closest(nums, target)
    nums.sort!
    closer_sum = nums[0] + nums[1] + nums[2]

    (0..nums.lenth-3).each do |i|
        left = i+1
        right = nums.length-1
        while left < right
            current_sum = nums[i] + nums[left] + nums[right]

            if (current_sum - target).abs < (closer_sum - target).abs
                closer_sum = current_sum
            end

            if current_sum > target
                right -= 1
            elsif current_sum < target
                left += 1
            else
                return current_sum
            end
        end
    return closer_sum
    end
end