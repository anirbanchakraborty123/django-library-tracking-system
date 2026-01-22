import random

# Solution 1 
rand_list = [random.randint(1,20) for _ in range(10)]

# Solution 2
list_comprehension_below_10 = [n for n in rand_list if n < 10]

# Solution 3:
# 1st Approach using lambda + filter
lambda_filter_below_10 = list(filter(lambda n: n < 10, rand_list ))

#2nd Approach
def below_10(n):
    if n < 10:
        return n

filter_below_10 = filter(below_10, rand_list)

print("Solution 1: ", rand_list)
print("Solution 2: ", list_comprehension_below_10)
print("Solution 3: 1st approach ", lambda_filter_below_10)
print("Solution 3: 2nd approach ", filter_below_10)

