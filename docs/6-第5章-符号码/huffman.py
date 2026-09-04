import heapq
import itertools
import math
import sys


class Symbol:
    def __init__(self, name: str, prob: float):
        self.name = name
        self.prob = prob
        self.code = ""


class CodeBook:
    def __init__(self, symbols: list[Symbol]):
        self._order = [s.name for s in symbols]
        self.symbols = {s.name: s for s in symbols}

    def __repr__(self):
        result = ""
        for name in self._order:
            s = self.symbols[name]
            result += f"{s.name} {s.prob:6.5f} {s.code}\n"
        return result

    def expected_length(self):
        return sum(s.prob * len(s.code) for s in self.symbols.values())

    def entropy(self):
        return -sum(s.prob * math.log2(s.prob) for s in self.symbols.values())


def huffman(symbols: list[Symbol]) -> CodeBook:
    heap = []

    counter = itertools.count()

    for s in symbols:
        heapq.heappush(heap, (s.prob, next(counter), [s]))

    while len(heap) > 0:
        prob1, _, symbols1 = heapq.heappop(heap)

        if len(heap) == 0:
            return CodeBook(symbols1)

        prob2, _, symbols2 = heapq.heappop(heap)

        for s1 in symbols1:
            s1.code = "0" + s1.code

        for s2 in symbols2:
            s2.code = "1" + s2.code

        heapq.heappush(heap, (prob1 + prob2, next(counter), symbols1 + symbols2))


def prob(name: str, p0: float):
    p = 1
    for c in name:
        p = p * p0 if c == "0" else p * (1 - p0)
    return p


def x_n(n: int, p0: float):
    names = [""]
    for _ in range(0, n):
        next_names = []
        for name in names:
            next_names += [name + "0", name + "1"]
        names = next_names

    # print("n = ", n, ", names = ", names)

    symbols = [Symbol(name, prob(name, p0)) for name in names]

    huffman_code = huffman(symbols)

    # print(f"code for n = {n}, p0 = {p0}, p1 = {1 - p0}\n{huffman_code}")
    print(
        f"expected length = {huffman_code.expected_length():5.2f}, entropy = {huffman_code.entropy():5.2f}"
    )

    print("------------------------------")


def ex21():
    x_n(2, 0.9)
    x_n(3, 0.9)
    x_n(4, 0.9)

    x_n(2, 0.6)
    x_n(4, 0.6)


def ex26():
    symbols = [Symbol("999", 0.999)] + [Symbol(str(i), 0.0001) for i in range(10)]
    huffman_code = huffman(symbols)

    print(huffman_code)
    print(huffman_code.entropy(), huffman_code.expected_length())


def ex27():
    symbols = [Symbol(str(i), 1 / 11) for i in range(11)]
    huffman_code = huffman(symbols)

    print(huffman_code)
    print(huffman_code.entropy(), huffman_code.expected_length())


def ex28():

    for total in [3, 7, 96, 125, 126, 127]:
        symbols = [Symbol(str(i), 1 / total) for i in range(total)]
        huffman_code = huffman(symbols)

        if total < 8:
            print(huffman_code)

        len_count = {}
        for name in huffman_code.symbols:
            len_count[len(huffman_code.symbols[name].code)] = (
                len_count.get(len(huffman_code.symbols[name].code), 0) + 1
            )

        print(f"total = {total}, len_count = {len_count}")
        print(huffman_code.expected_length() - huffman_code.entropy())


def ex29_cal(n: int, p0: float):
    names = [""]
    for _ in range(0, n):
        next_names = []
        for name in names:
            next_names += [name + "0", name + "1"]
        names = next_names

    symbols = [Symbol(name, prob(name, p0)) for name in names]

    huffman_code = huffman(symbols)

    print(f"n={n}, extra ratio={huffman_code.expected_length() / huffman_code.entropy() - 1:5.2f}")


def ex29():
    for i in range(1, 25):
        ex29_cal(i, 0.99)


if __name__ == "__main__":
    func_name = sys.argv[1] if len(sys.argv) > 1 else "ex21"
    globals()[func_name]()
