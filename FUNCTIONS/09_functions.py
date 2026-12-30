# Generator Function using Yield:

def even_generator(n):
    for i in range(2,n+1,2):
        yield i


for num in even_generator(20):
    print(num)