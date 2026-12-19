
num = 65875

# python code to find the largest number of digit swap by parity


def largest_number_of_digit_swap_by_parity(num):

        odd = []
        even = []
        num = list(str(num))
        for d in num:
            if int(d)%2==0:
                even.append(d)
            else:
                odd.append(d)

        odd.sort()
        even.sort()
        ans = []
        for d in num:
            if int(d)%2==0:
                ans.append(even.pop())
            else:
                ans.append(odd.pop())
        return int("".join(ans))

ans = largest_number_of_digit_swap_by_parity(num)
print(ans)


# ruby code to find the largest number of digit swap by parity


def largest_number_of_digit_swap_by_parity(num)
    num = num.to_s.chars
    odd = []
    even = []
    num.each do |d|
        if d.to_i % 2 == 0
            even<<d
        else
            odd<<d
        end
    end

    odd.sort!
    even.sort!

    ans = []

    num.each do |d|
        if d.to_i % 2 == 0
            ans<<even.pop
        else
            ans<<odd.pop
        end
    end

    ans.join.to_i
end