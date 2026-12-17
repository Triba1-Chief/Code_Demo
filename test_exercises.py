"""Run from the repository root with python -m unittest -v."""
import doctest
from itertools import combinations
from pathlib import Path
import unittest

from minesweeper.__main__ import make_board
from mystery_word import word_search_program as words
from qr_matrix.QRCode import QRCode
from qr_matrix.TxtData import TxtData
from queens.queens import check_queens


class ExerciseTests(unittest.TestCase):
    def test_queens_all_pairs(self):
        for a, b in combinations(range(64), 2):
            board = [[0] * 8 for _ in range(8)]
            r, c = divmod(a, 8)
            y, x = divmod(b, 8)
            board[r][c] = board[y][x] = 1
            expected = r == y or c == x or r + c == y + x or r - c == y - x
            self.assertEqual(check_queens(board), expected, (a, b))

    def test_mine_counts_and_clues(self):
        for rows, cols, mines in [(1, 1, 0), (3, 5, 14), (8, 8, 10)]:
            board = make_board(rows, cols, mines)
            actual = {(r, c) for r, row in enumerate(board)
                      for c, value in enumerate(row) if value == -1}
            self.assertEqual(len(actual), mines)
            for r, row in enumerate(board):
                for c, value in enumerate(row):
                    if value != -1:
                        near = sum(max(abs(y-r), abs(x-c)) == 1 for y, x in actual)
                        self.assertEqual(value, near)

    def test_invalid_board(self):
        for args in [(1, 1, 1), (0, 2, 0), (2, 3, -1)]:
            with self.assertRaises(ValueError):
                make_board(*args)

    def test_word_file(self):
        self.assertEqual(words.word_search_main("mystery_word/example.txt"), "PYTHON")

    def test_word_boundaries(self):
        self.assertFalse(words.valid_word_pos_direction(list("ABC"), "AC", 0, -1))
        self.assertFalse(words.valid_word_pos_direction(list("ABC"), "CA", 2, 1))
        self.assertEqual(words.word_search(list("ABC"), []), "ABC")

    def test_word_examples(self):
        result = doctest.testmod(words)
        self.assertGreater(result.attempted, 0)
        self.assertEqual(result.failed, 0)

    def test_matrix_file(self):
        path = Path("qr_matrix/example.txt")
        qr = QRCode(path, "01/02/2024")
        self.assertEqual(qr.data.get_pixels(), 9)
        self.assertTrue(qr.equals(QRCode(path, "01/02/2024")))
        self.assertFalse(qr.is_corrupted(qr))

    def test_matrix_threshold(self):
        first = TxtData([[1, 0], [0, 1]])
        second = TxtData([[1, 0], [1, 1]])
        self.assertTrue(first.approximately_equals(second, 0.25))
        self.assertFalse(first.approximately_equals(second, 0.24))
