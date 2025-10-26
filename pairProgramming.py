class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        if len(secret) != len(guess):
            raise ValueError("Secret and guess must be of equal length.")

        bulls = 0
        cows = 0
        secret_cows_dict = {}
        guess_cows_dict = {}

        for i in range(len(secret)):
            if secret[i] == guess[i]:
                bulls += 1
            else:
                secret_cows_dict[secret[i]] = secret_cows_dict.get(secret[i], 0) + 1
                guess_cows_dict[guess[i]] = guess_cows_dict.get(guess[i], 0) + 1

        for num in secret_cows_dict:
            cows += min(secret_cows_dict[num], guess_cows_dict.get(num, 0))

        return f"{bulls}A{cows}B"

import unittest

class TestBullsAndCows(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_all_match(self):
        self.assertEqual(self.solution.getHint("1234", "1234"), "4A0B")

    def test_no_match(self):
        self.assertEqual(self.solution.getHint("1234", "5678"), "0A0B")

    def test_all_cows(self):
        self.assertEqual(self.solution.getHint("1234", "4321"), "0A4B")

    def test_mixed_case(self):
        self.assertEqual(self.solution.getHint("1807", "7810"), "1A3B")

    def test_repeated_digits_in_secret(self):
        self.assertEqual(self.solution.getHint("1122", "2211"), "0A4B")

    def test_repeated_digits_in_guess(self):
        self.assertEqual(self.solution.getHint("1123", "0111"), "1A1B")

    def test_empty_strings(self):
        self.assertEqual(self.solution.getHint("", ""), "0A0B")

    def test_unequal_lengths(self):
        with self.assertRaises(ValueError):
            self.solution.getHint("123", "1234")

# To run the tests
if __name__ == "__main__":
    unittest.main()
