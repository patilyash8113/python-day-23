'''
decorator is a function that takes a function , it creates a  new function inside its body (wrapper).Then it returns that new function 
'''
def decorators(func):
    def wrapper():
        print("I am about to eecute a function..")

        func()
        print("I have executed that function...")
    return wrapper
@decorators
def say_hello():
    print("Hello!")

say_hello()
'''
f will look something like this.
def f():
    print("I am about to eecute a function..")
    print("Hello!")
    print("I have executed that function...")
'''

# f=decorators(say_hello)
# f()