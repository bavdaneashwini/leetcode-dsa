nums = [0,1,1,1,1,1,0,0,0]


# Python function to find the continuous array in an array

def continuous_array(nums):
    max_len = 0

    for i in range(len(nums)):
        zeros = 0
        ones = 0
        for j in range(i, len(nums)):
            if nums[j] == 0:
                zeros += 1
            else:
                ones += 1

            if zeros == ones:
                max_len = max(max_len, j-i+1)
    return max_len

ans = continuous_array(nums)
print(ans)

# Ruby function to find the continuous array in an array

def continuous_array(nums)
    max_len = 0

    (0..nums.length-1).each do |i|
        zeros = 0
        ones = 0
        (i..nums.length-1).each do |j|
            if nums[j] == 0
                zeros += 1
            else
                ones += 1
            end

            if zeros == ones
                max_len = [max_len, j-i+1].max
            end
            
        end
    end
    return max_len
end

ans = continuous_array(nums)
puts ans
            
