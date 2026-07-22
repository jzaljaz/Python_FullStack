def decorator_fn(add):
    def wrapper(a,b):
        if a<b:
            a,b=b,a
        return add(a,b)
    return wrapper

@decorator_fn
def sub(a,b):
    print(a-b)

@decorator_fn
def div(a,b):
    print(a//b)

sub(2,5)
div(3,15)
