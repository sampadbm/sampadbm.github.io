---
themes: ["muted","colorful"]
category: science
---


### PROBLEM STATEMENT
You would like to design an efficient algorithm to raise an object A (a number, a square matrix, etc.) to a nonnegative integer power x.
The objects support an associative multiplication operation and have an identity I, so that I * A = A * I = A. Multiplication need not be commutative.
We also allow loops, branching, and ordinary integer operations on the exponent, including reading its binary representation. We count multiplications of the objects.


### SOLUTION
1. Naive Method

```python
def power_naive(A, x, I, multiply):
    # x must be an integer.
    if x < 0:
        raise ValueError("x must be nonnegative")
    if x == 0:
        return I
    acc = A
    for _ in range(x - 1):
        acc = multiply(acc, A)
    return acc
```

2. Efficient Method (repeated squaring)

```python
def power(A, x, I, multiply):
    # x must be an integer.
    if x < 0:
        raise ValueError("x must be nonnegative")
    if x == 0:
        return I

    acc = A  # the leading binary digit is always 1
    for bit in bin(x)[3:]:  # skip '0b1'; read remaining bits left to right
        acc = multiply(acc, acc)
        if bit == "1":
            acc = multiply(acc, A)
    return acc
```

Both functions take the identity and multiplication operation explicitly. For numbers, for example, `power(3, 7, 1, lambda a, b: a * b)` returns 2187. For a square NumPy array `A`, use `power(A, x, np.eye(A.shape[0], dtype=A.dtype), lambda a, b: a @ b)` after importing NumPy as `np`; `*` on NumPy arrays performs elementwise multiplication.

Why does this work? If the binary prefix read so far represents p, the accumulator is $A^p$. Reading the next bit b changes the prefix to $2p + b$. Squaring gives $A^{2p}$, and multiplying by A when b is 1 gives $A^{2p+1}$.

The binary conversion uses integer operations on x. These must be allowed separately; the availability of loops alone does not imply that halving or extracting bits is available.

If A is a matrix, this reduces the number of matrix multiplications from O(x) to O(log x) as x grows.

For x = 7 = 0b111, the naive method needs 6 multiplications. The efficient code starts with A and computes $A^2$, $A^3$, $A^6$, and $A^7$: 2 squarings and 2 multiplications by A, for 4 multiplications total.

For x = 15 = 0b1111, the naive method needs 14 multiplications. The efficient code computes $A^2$, $A^3$, $A^6$, $A^7$, $A^{14}$, and $A^{15}$: 3 squarings and 3 multiplications by A, for 6 multiplications total.

For x >= 1, there are $\lfloor \log_2 x \rfloor + 1$ binary digits. The efficient code performs exactly $\lfloor \log_2 x \rfloor$ squarings and $\operatorname{popcount}(x) - 1$ other multiplications, where popcount counts the 1 bits in x. The total is at most $2\lfloor \log_2 x \rfloor$. For x = 0, both functions return I without any multiplications; for x = 1, both return A without any multiplications.

This counts whole-object multiplications, not scalar operations within a matrix product. For n-by-n matrices using the usual O(n^3) multiplication algorithm, the efficient method takes O(n^3 log x) arithmetic operations for x >= 2. This arithmetic-operation count does not account for growing integer sizes when computing exact integer powers.

Repeated squaring is efficient, but it does not always use the fewest possible multiplications. For example, $A^{15}$ can be computed in 5 multiplications by building $A^2$, $A^3$, $A^6$, $A^{12}$, then $A^{15} = A^{12} A^3$.
