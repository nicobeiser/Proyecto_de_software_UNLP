from src import calculator

def main():
    num1 = float(input("Ingrese el primer numero:"))
    num2 = float(input("Ingrese el segundo numero:"))
    operator = input("Ingrese el operador de la operación a realizar:")
    result = calculator.calculate(num1, operator, num2)
    print(f"El resultado es: {result}")
    
if __name__ == "__main__":
    main()