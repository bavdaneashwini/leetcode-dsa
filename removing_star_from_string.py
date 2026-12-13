s = "leet**cod*e"

# python code to remove all stars from the string

def remove_stars(s):

    stack = []

    for char in s:
        if char == '*':
            if stack:
                stack.pop()
        else:
            stack.append(char)

    return ''.join(stack)

ans = remove_stars(s)
print(ans)


# ruby code to remove all stars from the string

def remove_stars(s)
    stack = []

    s.each_char do |c|
        if c == '*'
            if !stack.empty?
                stack.pop
            end
        else

            stack.push(c)
        end
    end

    return stack.join
end
ans = remove_stars(s)
puts(ans)
