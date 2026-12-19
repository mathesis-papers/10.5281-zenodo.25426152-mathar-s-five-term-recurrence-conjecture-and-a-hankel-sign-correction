from fractions import Fraction
from math import comb


def source_sum(index):
    total = 0
    for upper in range(index + 1):
        for inner in range(upper + 1):
            residual = index - upper - inner
            if 0 <= residual <= upper - inner:
                total += comb(upper - inner, residual) * comb(upper, inner) * comb(2 * residual, residual)
    return total


def moments(bound):
    # The coefficient of z^n in 1/(1-z-(1+y)z^2) is a polynomial in y.
    older, current = [0], [1]
    for n in range(bound + 1):
        yield sum(v * comb(2*m, m) for m, v in enumerate(current))
        following = current + [0]
        for m, v in enumerate(older):
            following[m] += v
            following[m + 1] += v
        older, current = current, following


def multiply(left, right, degree):
    return [sum(left[index] * right[power - index]
                for index in range(power + 1)
                if index < len(left) and power - index < len(right))
            for power in range(degree + 1)]


def determinant(matrix):
    matrix = [[Fraction(value) for value in row] for row in matrix]
    product = Fraction(1)
    for column in range(len(matrix)):
        pivot_row = next((row for row in range(column, len(matrix)) if matrix[row][column]), None)
        if pivot_row is None:
            return 0
        if pivot_row != column:
            matrix[column], matrix[pivot_row] = matrix[pivot_row], matrix[column]
            product = -product
        pivot = matrix[column][column]
        product *= pivot
        for row in range(column + 1, len(matrix)):
            scale = matrix[row][column] / pivot
            for entry in range(column + 1, len(matrix)):
                matrix[row][entry] -= scale * matrix[column][entry]
            matrix[row][column] = 0
    assert product.denominator == 1
    return product.numerator


def hankel(terms, index):
    return determinant([[terms[row + column] for column in range(index + 1)]
                        for row in range(index + 1)])


def main():
    bound = 60
    terms = [source_sum(index) for index in range(bound + 1)]
    recurrence = [1, 1, 4, 7]
    for index in range(4, bound + 1):
        numerator = ((2 * index - 1) * recurrence[index - 1]
                     + 5 * (index - 1) * recurrence[index - 2]
                     - 3 * (2 * index - 3) * recurrence[index - 3]
                     - 5 * (index - 2) * recurrence[index - 4])
        value, remainder = divmod(numerator, index)
        assert remainder == 0
        recurrence.append(value)
    assert terms == recurrence
    assert terms == list(moments(bound))
    printed = [1, 1, 4, 7, 21, 46, 127, 309, 832, 2131, 5709, 15010,
               40281, 107423, 289314, 778087, 2103361, 5687938, 15427099,
               41880357, 113912236, 310148223, 845598389, 2307657222,
               6304306171, 17237338021, 47170965082, 129181447969,
               354027263457, 970851960736, 2664008539017]
    assert terms[:len(printed)] == printed
    polynomial = [1, -2, -5, 6, 5]
    assert multiply(polynomial, multiply(terms, terms, bound), bound) == [1] + [0] * bound
    print('A186335 sum, polynomial moments and recurrence with initial values agree for n=0..60.')
    print('The 31 printed A186335 terms agree. P*A^2=1 through degree 60.')

    hankel_bound = 22
    base = [(-1)**(index // 2) * comb(2 * (index // 2), index // 2)
            for index in range(2 * hankel_bound + 1)]
    translated = [sum(comb(index, offset) * base[offset] for offset in range(index + 1))
                  for index in range(len(base))]
    numerator = [1, -3, 6, -8]
    linked = []
    for index in range(hankel_bound + 1):
        value = numerator[index] if index < len(numerator) else 0
        if index >= 2:
            value -= 12 * linked[index - 2]
        if index >= 4:
            value -= 16 * linked[index - 4]
        linked.append(value)
    linked_printed = [1, -3, -6, 28, 56, -288, -576, 3008, 6016, -31488,
                      -62976, 329728, 659456, -3452928, -6905856, 36159488,
                      72318976, -378667008, -757334016, 3965452288, 7930904576,
                      -41526755328, -83053510656]
    assert linked == linked_printed
    actual = [hankel(terms, index) for index in range(hankel_bound + 1)]
    assert actual[2] == 6 and linked[2] == -6
    lucas = [2, 1]
    for _ in range(hankel_bound):
        lucas.append(lucas[-2] + lucas[-1])
    for index, value in enumerate(linked):
        assert hankel(base, index) == hankel(translated, index) == value
        q = (index + 1) // 2
        assert actual[index] == (-1)**q * value
        assert 2 * value == (-1)**q * 2**index * lucas[2*q]
        assert (actual[index] != (-1)**index * value) == (index % 4 in (2, 3))
    print('Hankel determinants of A186335, A128057 and A128058 agree with the formulas for n=0..22.')
    print('The first 23 printed A128056 terms agree with the rational generating function.')
    print('The Lucas formula holds and the sign (-1)^n fails exactly at residues 2 and 3 modulo 4 for n=0..22.')
    print('At n=2 the A186335 and A128056 Hankel values are 6 and -6, respectively.')


if __name__ == '__main__':
    main()
