class ReverseNumber:
    def __init__(self, number1):
        self.number1 = number1

    def reverseNumber(self):
        if self.number1 < 0:
            reversed_number = -int(str(abs(self.number1))[::-1])
        else:
            reversed_number = int(str(self.number1)[::-1])

        print(reversed_number)

# Example usage:
obj = ReverseNumber(-123)
obj.reverseNumber()  # Output: -321