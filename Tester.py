class Tester:
    def __init__(self) -> None:
        self.test_no = 1

    def test_expected(self, expected, got):
        passed = got == expected
        if not passed:
            print(f"Failed test {self.test_no}. Expect: {expected}, got {got}.")
        else:
            print(f"Passed test {self.test_no}")
        self.test_no += 1
