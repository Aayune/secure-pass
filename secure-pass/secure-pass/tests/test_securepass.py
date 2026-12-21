import unittest

from securepass import GROUPS, check, generate


class SecurePassTests(unittest.TestCase):
    def test_generate_length_and_groups(self):
        password = generate(20)
        self.assertEqual(len(password), 20)
        for group in GROUPS:
            self.assertTrue(any(c in group for c in password))

    def test_generate_rejects_bad_length(self):
        for length in (8, 500):
            with self.assertRaises(ValueError):
                generate(length)

    def test_check(self):
        self.assertEqual(check(""), "weak")
        self.assertEqual(check("password123"), "weak")
        self.assertEqual(check("aaaaaaaaaaaaaaaa"), "weak")
        self.assertEqual(check("Tr7!kQ9#mZ2$vL5x"), "strong")


if __name__ == "__main__":
    unittest.main()
