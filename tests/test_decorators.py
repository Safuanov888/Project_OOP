import unittest

from app.decorators import log_call


class DecoratorTests(unittest.TestCase):
    def test_exception_is_preserved(self) -> None:
        @log_call
        def example() -> None:
            raise ValueError("Test error")

        with self.assertRaisesRegex(ValueError, "Test error"):
            example()


if __name__ == "__main__":
    unittest.main()
