def apply_twice(func,value):
    return func(func(value))

print(apply_twice(lambda x:x*x,10))

def shout(text):
    return text.upper()+"!"


print(apply_twice(shout,"bro"))