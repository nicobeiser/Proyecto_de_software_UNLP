def substract(a,b):
    return a - b

def divide(a, b) :
    try: 
        return a/b
    except ZeroDivisionError as e:
        print("no se puede dividir por 0")
    
def add(a,b):
    return a + b

def multiply (a, b):
    return a * b