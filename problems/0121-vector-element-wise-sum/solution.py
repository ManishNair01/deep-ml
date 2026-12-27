def vector_sum(a: list[int|float], b: list[int|float]) -> list[int|float]:
    # Return the element-wise sum of vectors 'a' and 'b'.
    # If vectors have different lengths, return -1.
    sum = []
    if len(a) == len(b):
        for i in range(0, len(a)):
            temp = a[i] + b[i]
            sum.append(temp)
        return sum
    else:
        return  -1
    pass