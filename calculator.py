class calculator:
    def __init__ (self, number1 ,number2):
        self. number1 = number1
        self. number2 = number2

    def multiplication(self):
        return self.number1 * self.number2

result = calculator(45,65)
print("multiplication" , result.multiplication())
