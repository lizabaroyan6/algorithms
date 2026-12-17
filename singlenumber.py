#single number 1
def single_number(nums):
    result = 0
    for x in nums:
        result ^= x
    return result


print(single_number([4, 1, 2, 1, 2]))


#single number 2
def single_number_2(nums):
    ones = 0
    twos = 0
    for x in nums:
        ones = (ones ^ x) & ~twos
        twos = (twos ^ x) & ~ones
    return ones


print(single_number_2([2, 2, 3, 2]))
print(single_number_2([0, 1, 0, 1, 0, 1, 99]))