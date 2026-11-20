nums = [2,7,11,15]
target = 9

# python function to find two numbers that add up to a target

def two_sum(nums, target):
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]
                
ans  = two_sum(nums, target)
print(ans)

#optimized python function to find two numbers that add up to a target

class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        seen = {}

        for i, num in enumerate(nums):
            complement = target - num

            if complement in seen:
                return [seen[complement], i]

            seen[num] = i


# ruby function to find two numbers that add up to a target
def two_sum(nums, target)
    (0...nums.length).each do |i|
        (i+1...nums.length).each do |j|
            return [i, j] if nums[i] + nums[j] == target
        end
    end
end

ans = two_sum(nums, target)
puts ans