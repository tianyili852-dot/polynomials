
# ============================================================
#                     POLYNOMIAL CLASS
# ============================================================

class Polynomial:

    def __init__(self, coefficients):
        """
        Initialize a polynomial using a list of coefficients.

        The index of each coefficient represents the power of x.
        For example, [1, 4, 9, 5] represents:
        1 + 4x + 9x^2 + 5x^3
        """
        self.coefficients = coefficients

    def print_polynomial(self):
        """Print each term of the polynomial."""

        for i in range(len(self.coefficients)):
            print(self.coefficients[i], "x^", i)

    def evaluation(self, x):
        """Evaluate the polynomial at a given value of x."""

        result = 0

        # Calculate each term and add it to the result
        for i in range(len(self.coefficients)):
            result += self.coefficients[i] * (x ** i)

        return result

    def add_polynomial(self, secondary):
        """Add two polynomials and return a new polynomial."""

        result = []

        # Copy the coefficients to avoid modifying the originals
        a = list(self.coefficients)
        b = list(secondary.coefficients)

        # Add zeros until both lists have the same length
        while len(a) < len(b):
            a.append(0)

        while len(b) < len(a):
            b.append(0)

        # Add coefficients with matching powers
        for i in range(len(a)):
            result.append(a[i] + b[i])

        return Polynomial(result)

    def multiply_polynomial(self, secondary):
        """Multiply two polynomials and return a new polynomial."""

        # Create a list large enough to store every resulting term
        result = [0] * (
            len(self.coefficients) + len(secondary.coefficients) - 1
        )

        # Multiply every term of the first polynomial
        # by every term of the second polynomial
        for i in range(len(self.coefficients)):
            for j in range(len(secondary.coefficients)):

                # When multiplying terms, their powers are added
                # and their coefficients are multiplied
                result[i + j] += (
                    self.coefficients[i] * secondary.coefficients[j]
                )

        return Polynomial(result)


# ============================================================
#                     TESTING SECTION
# ============================================================

# Create a separator to organize the output
separator = "-" * 45


# ------------------------------------------------------------
# Test 1: Create and evaluate two polynomials
# ------------------------------------------------------------

coefficient = [1, 4, 9, 5]
coefficient2 = [3, 1, 7]

polynomial1 = Polynomial(coefficient)
polynomial2 = Polynomial(coefficient2)

print("Polynomial 1:")
polynomial1.print_polynomial()
print("Coefficients:", polynomial1.coefficients)
print("Evaluation at x = 2:", polynomial1.evaluation(2))

print(separator)

print("Polynomial 2:")
polynomial2.print_polynomial()
print("Coefficients:", polynomial2.coefficients)
print("Evaluation at x = 2:", polynomial2.evaluation(2))

print(separator)


# ------------------------------------------------------------
# Test 2: Polynomial addition
# ------------------------------------------------------------

polynomial3 = polynomial1.add_polynomial(polynomial2)

print("Polynomial Addition:")
polynomial3.print_polynomial()
print("Coefficients:", polynomial3.coefficients)
print("Evaluation at x = 2:", polynomial3.evaluation(2))

print(separator)


# ------------------------------------------------------------
# Test 3: Polynomial multiplication
# ------------------------------------------------------------

polynomial4 = polynomial1.multiply_polynomial(polynomial2)

print("Polynomial Multiplication:")
polynomial4.print_polynomial()
print("Coefficients:", polynomial4.coefficients)
print("Evaluation at x = 2:", polynomial4.evaluation(2))

print(separator)


# ------------------------------------------------------------
# Test 4: Multiply (1 + 2x) by (2x)
# ------------------------------------------------------------

coefficient3 = [1, 2]
coefficient4 = [0, 2]

polynomial5 = Polynomial(coefficient3)
polynomial6 = Polynomial(coefficient4)

print("Polynomial 5:")
polynomial5.print_polynomial()

print(separator)

print("Polynomial 6:")
polynomial6.print_polynomial()

print(separator)

# Multiply the two polynomials
polynomial7 = polynomial5.multiply_polynomial(polynomial6)

print("Multiplication Result:")
polynomial7.print_polynomial()

print(separator)


# ------------------------------------------------------------
# Test 5: Create a zero polynomial
# ------------------------------------------------------------

coefficient5 = [0]
polynomial8 = Polynomial(coefficient5)

print("Zero Polynomial:")
polynomial8.print_polynomial()

print(separator)


# ------------------------------------------------------------
# Test 6: Addition with a zero polynomial
# ------------------------------------------------------------

# Adding zero should leave the original polynomial unchanged
polynomial9 = polynomial8.add_polynomial(polynomial5)

print("Addition with Zero:")
polynomial9.print_polynomial()

print(separator)


# ------------------------------------------------------------
# Test 7: Multiplication with a zero polynomial
# ------------------------------------------------------------

# Multiplying by zero should produce a zero polynomial
polynomial10 = polynomial8.multiply_polynomial(polynomial5)

print("Multiplication with Zero:")
polynomial10.print_polynomial()

print(separator)



