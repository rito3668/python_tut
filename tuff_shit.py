nums = [-12, 3, 11, 47, 0, -5, 22, 9, 18, -33, 101, 14]
def tuff_shit(nums):
    ans = [x for x in nums if x>=0]
    ans = [x for x in ans if x>10]
    ans = [x/2 for x in ans ]
    ans = sorted(ans,reverse=True)
    return ans

print(tuff_shit(nums))