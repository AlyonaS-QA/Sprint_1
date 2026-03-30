def digit_root(num):
    while num>=10:
        num_str = str(num)
        dig_root = 0
        for n in num_str:
            dig_root += int(n)
        num = dig_root
    
    return num