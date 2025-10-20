import unittest

def min_path(triangle: list) -> int:
    base = triangle[-1][:]
    for i in reversed(range(len(triangle)-1)):
        for j in range(len(triangle[i])):
            base[j] = triangle[i][j] + min(base[j], base[j + 1])
    return base[0]


class Test(unittest.TestCase):

    def test_1(self):
        self.assertEqual(min_path([[-1]]), -1)

    def test_2(self):
        triangle = [[2], [3, 4], [6, 5, 7], [4, 3, 8, 3]]
        self.assertEqual(min_path(triangle), 13)

    def test_3(self):
        triangle = [[-1], [2, 3], [1, -1, -3]]
        self.assertEqual(min_path(triangle), -1)

    def test_4(self):
        triangle = [[10000000000], [5000000000, 6000000000], [1000000000, 2000000000, 3000000000]]
        self.assertEqual(min_path(triangle), 16000000000)

    def test_5(self):
        triangle = [[-1], [2, 3], [1, -3, -1], [19, 47, -30, 0], [-4, 54, 23, 49, 18]]
        self.assertEqual(min_path(triangle), -9)


if __name__ == "__main__":
    unittest.main()