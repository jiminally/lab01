class FourBasicOpt:
    """
    For the four basic arithmetic operations.
    Class can be used to add(addition), subtract(subtraction), divide(division) and multiply(multiplication).
    """
    def add(self, x, y):
        return x + y

    def subtract(self, x, y):
        return x - y

    def divide(self, x, y):
        # 0으로 나누는 경우 예외 처리가 필요할 수 있으나, 교재 코드 그대로 0 반환 혹은 나눗셈 수행
        if y == 0:
            return 0
        return x / y

    def multiply(self, x, y):
        return x * y