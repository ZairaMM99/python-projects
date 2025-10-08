# FizzBuzz: imprime números del 1 al 100
# pero reemplaza los múltiplos de 3 con "Fizz",
# los múltiplos de 5 con "Buzz" y los múltiplos de ambos con "FizzBuzz"

for number in range(1, 101):  # Recorre los números del 1 al 100
    if number % 3 == 0 and number % 5 == 0:
        # Si el número es divisible por 3 y 5, imprime "FizzBuzz"
        print("FizzBuzz")
    elif number % 3 == 0:
        # Si el número es divisible solo por 3, imprime "Fizz"
        print("Fizz")
    elif number % 5 == 0:
        # Si el número es divisible solo por 5, imprime "Buzz"
        print("Buzz")
    else:
        # Si el número no es divisible ni por 3 ni por 5, imprime el número
        print(number)
