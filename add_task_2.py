def digit_root(num):
    while num > 9:
        num_sum = 0
        for ns in str (num):
            num_sum += int (ns)
        num = num_sum
    return num

print(digit_root(4851))
print(digit_root(97569))
print(digit_root(889987))