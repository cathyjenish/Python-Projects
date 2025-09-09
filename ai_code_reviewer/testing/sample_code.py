def calculate_fibonacci(n):
    if n <= 0:
        return "Input should be positive integer"
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    else:
        fib_sequence = [0, 1]
        for i in range(2, n):
            next_num = fib_sequence[i-1] + fib_sequence[i-2]
            fib_sequence.append(next_num)
        return fib_sequence

def process_data(data):
    result = []
    for item in data:
        if item % 2 == 0:
            result.append(item * 2)
        else:
            result.append(item * 3)
    return result

class DataProcessor:
    def __init__(self, data):
        self.data = data
    
    def analyze(self):
        total = sum(self.data)
        average = total / len(self.data) if self.data else 0
        return {"total": total, "average": average}
    
    def filter_data(self, threshold):
        return [x for x in self.data if x > threshold]

# This function has some style issues for testing
def bad_style_function(  x,y  ):
    z=x+y
    if z>10:
        return "Large"
    else:
        return "Small"
