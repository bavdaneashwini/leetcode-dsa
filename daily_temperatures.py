temperatures = [73, 74, 75, 71, 69, 72, 76, 73]

#python code to find the number of days until a warmer temperature for each day in the list

def daily_temperatures(temperatures):

    result = [0] * len(temperatures)

    stack = []

    for i in range(len(temperatures)):
        while stack and temperatures[i]>temperatures[stack[-1]]:
            j = stack.pop()
            result[j] = i-j

        stack.append(i)
    return result

ans = daily_temperatures(temperatures)
print(ans)


#python brute force approach

def daily_temperatures_brute_force(temperatures):

    result = [0] * len(temperatures)

    for i in range(len(temperatures)):
        for j in range(i+1, len(temperatures)):
            if temperatures[j]>temperatures[i]:
                result[i] = j-i
                break

    return result

ans = daily_temperatures_brute_force(temperatures)
print(ans)


# ruby code to find the number of days until a warmer temperature for each day in the list

def daily_temperatures_ruby(temperatures)
    result = Array.new(temperatures.length, 0)

    stack = []

    (0..temperatures.length-1).each do |i|
        while !stack.empty? && temperatures[i] > temperatures[stack[-1]]
            j = stack.pop
            result[j] = i - j
        end
        stack.push(i)
    end

    return result
end

ans = daily_temperatures_ruby(temperatures)
puts(ans.inspect)


# ruby brute force approach

def daily_temperatures_brute_force_ruby(temperatures)
    result = Array.new(temperatures.length,0)

    (0..temperatures.length-1).each do |i|
        (i+1..temperatures.length-1).each do |j|
            if temperatures[j] > temperatures[i]
                result[i] = j-i
                break
            end
        end
    end
    return result
end

ans = daily_temperatures_brute_force_ruby(temperatures)
puts(ans.inspect)