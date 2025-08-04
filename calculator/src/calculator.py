from src import operations

def calculate(a, operator, b):
   if operator == "+":
       return operations.add( a, b)
   elif operator == "*":
       return operations.multiply( a, b)
   elif operator == "/":
       return operations.divide( a, b)
   elif operator == "-":
       return operations.substract( a, b)
   else: raise ValueError("operador no valido"+operator)