def repeat(n):
    def decorators(func):
        def wrapper(a):
            for i in range(n):
                func(a)
        return wrapper
    return decorators 

@repeat(7)

def say_hello(a):
    print(f"Hello! {a}")

'''
it replaces the function say_hello with this
def decorators(func):
        def wrapper(a):
            for i in range(n):
                func(a)
        return wrapper
'''

say_hello("yash")