def square(n):
    return n*n

print(square(5))  # Example usage


nums = [1,2,3,4,5,6,7,8,9,10]
def whatever(nums):
    ans = []
    evens = [x for x in nums if x%2==0]
    ans = [x*2 for x in evens]
    return ans

print(whatever(nums))

def greet(name,prefix="Professor"):
    return f"{prefix} {name}"

print(greet("Smith","dr."))

shit = [x for x in nums if x%2==0]
print(shit)