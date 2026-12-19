num = "6777133339"


# python code to find the largest 3 same number in a string

def largest_3_same_number_in_string(num):

    ans = ""
    for i in range(len(num)-2):
        if num[i] == num[i+1] ==num[i+2]:
            ans = max(ans, num[i:i+3])

    return ans


ans = largest_3_same_number_in_string(num)
print(ans)


#python code to find the largest 3 same number in a string

def largest_3_same_number_in_string(num):
    
    for s in (9,-1, -1):
        if str(s)*3 in num:
            return str(s)*3
    return ""

ans = largest_3_same_number_in_string(num)
print(ans)
    

# ruby code to find the largest 3 same number in a string
def largest_3_same_number_in_string(num)
    ans = ""
    (0..num.length-2).each do |i|
        if num[i] == num[i+1] && num[i]== num[i+2]
            ans = [ans, num[i..i+2]].max
        end
    end
    return ans
end