def fib_at(n: int) -> int:
    """Return the n-th Fibonacci number.

    Args:
        n: Non-negative integer index

    Returns:
        The n-th Fibonacci number (fib(0)=0, fib(1)=1)

    Raises:
        ValueError: If n is negative
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    if n == 0:
        return 0
    if n == 1:
        return 1

    prev, curr = 0, 1
    for _ in range(2, n + 1):
        prev, curr = curr, prev + curr
    return curr