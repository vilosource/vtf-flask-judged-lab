def is_perfect_number(n: int) -> bool:
    if n <= 0:
        raise ValueError("n must be positive")
    if n == 1:
        return False

    sum_divisors = 1
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            sum_divisors += i
            if i != n // i:
                sum_divisors += n // i

    return sum_divisors == n