from math import gcd


class Rational:
    def __init__(self, n, d=1):
        if isinstance(n, str):
            parts = n.split('/')
            if len(parts) == 1:
                self._n = int(parts[0])
                self._d = d
            else:
                self._n = int(parts[0])
                self._d = int(parts[1])
        else:
            self._n = int(n)
            self._d = int(d)

        if self._d == 0:
            raise ValueError("Знаменник не може бути 0")

        self._normalize()

    def _normalize(self):
        g = gcd(self._n, self._d)
        self._n //= g
        self._d //= g
        if self._d < 0:
            self._n *= -1
            self._d *= -1

    def __str__(self):
        return f"{self._n}/{self._d}"

    def __repr__(self):
        return str(self)

    def _to_rational(self, other):
        if isinstance(other, Rational):
            return other
        if isinstance(other, int):
            return Rational(other)
        raise TypeError

    def __add__(self, other):
        other = self._to_rational(other)
        return Rational(self._n * other._d + self._d * other._n, self._d * other._d)

    def __sub__(self, other):
        other = self._to_rational(other)
        return Rational(self._n * other._d - self._d * other._n, self._d * other._d)

    def __mul__(self, other):
        other = self._to_rational(other)
        return Rational(self._n * other._n, self._d * other._d)

    def __truediv__(self, other):
        other = self._to_rational(other)
        if other._n == 0:
            raise ZeroDivisionError
        return Rational(self._n * other._d, self._d * other._n)

    def __call__(self):
        return self._n / self._d

    def __getitem__(self, key):
        if key == 'n':
            return self._n
        if key == 'd':
            return self._d
        raise KeyError

    def __setitem__(self, key, value):
        if key == 'n':
            self._n = int(value)
        elif key == 'd':
            if value == 0:
                raise ValueError
            self._d = int(value)
        else:
            raise KeyError
        self._normalize()


def eval_rational_expression(expr):
    tokens = expr.split()
    res = []
    for el in tokens:
        if el in "+-*/":
            res.append(el)
        else:
            res.append(f"Rational('{el}')")
    expr2 = " ".join(res)
    return eval(expr2)


if __name__ == "__main__":
    r1 = Rational(5)
    r2 = Rational('5')
    r3 = Rational(3, 4)
    r4 = Rational('3/4')

    print(r1)
    print(r2)
    print(r3)
    print(r4)

    print(r1 * r2)
    print(r1 + r2)

    s = "4 - 92 - 79 * 59 * 90/16 * 75 - 55 * 82/41 * 19"

    print(eval(s))

    result = eval_rational_expression(s)
    print(result)
    print(result())