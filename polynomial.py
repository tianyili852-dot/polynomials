676767676767676771234567890987654321234567890
999



class Polynomial:

    def __init__(self, coefficients):
        self.coefficients = coefficients

    def print_polynomial(self):
        for i in range(len(self.coefficients)):
            print(self.coefficients[i], "x^", i)

    def evaluation(self, x):
        result = 0

        for i in range(len(self.coefficients)):
            result += self.coefficients[i] * (x ** i)  

        return result

    def add_polynomial(self, secondary):
        result = []

        a = list(self.coefficients)
        b = list(secondary.coefficients)

        while len(a) < len(b):
            a.append(0)

        while len(b) < len(a):
            b.append(0)

        for i in range(len(a)):
            result.append(a[i] + b[i]) 

        return Polynomial(result)

    def multiply_polynomial(self, secondary):
        result = [0] * (len(self.coefficients) + len(secondary.coefficients) - 1)
        
        for i in range(len(self.coefficients)):
            for j in range(len(secondary.coefficients)):
                result[i + j] += self.coefficients[i] * secondary.coefficients[j]
                
        return Polynomial(result)

coefficient = [1, 4, 9, 5]
coefficient2 = [3, 1, 7]

polynomial1 = Polynomial(coefficient)
polynomial2 = Polynomial(coefficient2)


polynomial1.print_polynomial()
print(polynomial1.coefficients)
print(polynomial1.evaluation(2))
print("-----------------------------------------")
polynomial2.print_polynomial()
print(polynomial2.coefficients)
print(polynomial2.evaluation(2))
print("-----------------------------------------")
polynomial3 = polynomial1.add_polynomial(polynomial2)
polynomial3.print_polynomial()
print(polynomial3.coefficients)
print(polynomial3.evaluation(2))
print("-----------------------------------------")
polynomial4 = polynomial1.multiply_polynomial(polynomial2)
polynomial4.print_polynomial()
print(polynomial4.coefficients)
print(polynomial4.evaluation(2))
print(polynomial3.evaluation(2))
print("-----------------------------------------")
coefficient3 = [1, 2]
coefficient4 = [0, 2]

polynomial5 = Polynomial(coefficient3)
polynomial6 = Polynomial(coefficient4)


polynomial5.print_polynomial()
print("-----------------------------------------")
polynomial6.print_polynomial()
print("-----------------------------------------")
polynomial7 = polynomial5.multiply_polynomial(polynomial6)

polynomial7.print_polynomial()
print("-----------------------------------------")
coefficient5 =[0]
polynomial8 = Polynomial(coefficient5)
polynomial8.print_polynomial()
print("-----------------------------------------")
polynomial9 = polynomial8.add_polynomial(polynomial5)
polynomial9.print_polynomial()
print("-----------------------------------------")
polynomial10 = polynomial8.multiply_polynomial(polynomial5)
polynomial10.print_polynomial()








