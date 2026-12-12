from Tester import Tester


class Solution:
    """O(n) since we evaluate each number in list once"""

    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        remaining = []  # Final list after doing comparisons

        for a in asteroids:
            # Push positive numbers or negatives if no positives
            if a > 0 or len(remaining) == 0 or remaining[-1] < 0:
                remaining.append(a)
                continue

            b = self.pop_smaller(remaining, a)
            if not b:
                continue
            elif abs(a) == b:
                continue
            elif b > abs(a):
                remaining.append(b)

        return remaining

    def pop_smaller(self, items: list[int], test: int) -> int | None:
        """Pop items as long as they're smaller than test num

        Args:
            items (list[int]): stack to pop from
            a (int): number to compare popped item with

        Returns:
            int | None: last popped or None if all popped
        """
        while len(items) and items[-1] > 0:
            item = items.pop()
            if item >= abs(test):
                return item
            elif len(items) == 0 or items[-1] < 0:
                items.append(test)
                return None


if __name__ == "__main__":
    t = Tester()

    # fmt: off
    t.test_expected([-2,-2,-2], Solution().asteroidCollision([-2,-2,1,-2]))
    t.test_expected([], Solution().asteroidCollision([2,-1,1,-2]))
    t.test_expected([], Solution().asteroidCollision([1,2,-2,-1]))
    t.test_expected([], Solution().asteroidCollision([1,1,-1,-1]))
    t.test_expected([1], Solution().asteroidCollision([1,2,-1,-2]))
    t.test_expected([], Solution().asteroidCollision([1,-1,2,-2]))
    t.test_expected( [-2, 1], Solution().asteroidCollision([-2, 1, 2, -2]))
    t.test_expected([-6, 2, 4], Solution().asteroidCollision([3, -2, 5, -6, 2, -1, 4]))
    t.test_expected([-6, 2, 4], Solution().asteroidCollision([3, 5, -6, 2, -1, 4]))
    t.test_expected([-6, 2, 4], Solution().asteroidCollision([3, -6, 2, -1, 4]))
    t.test_expected([-6, 2, 4], Solution().asteroidCollision([-6, 2, -1, 4]))
    t.test_expected([-6, 2, 4], Solution().asteroidCollision([-6, 2, 4]))
    t.test_expected([2, 10], Solution().asteroidCollision([2, 10, -5]))
    t.test_expected([5, 10], Solution().asteroidCollision([5, 10, -5]))
    t.test_expected([6, 10], Solution().asteroidCollision([6, 10, -5]))
    t.test_expected([10], Solution().asteroidCollision([10, 2, -5]))
    t.test_expected( [-2, -1, 1, 2], Solution().asteroidCollision([-2, -1, 1, 2]))
    t.test_expected( [-2, -2, -2, -2], Solution().asteroidCollision([-2, -2, -2, -2]))
    t.test_expected( [-2, -2], Solution().asteroidCollision([-2, 1, -1, -2]))
    t.test_expected( [], Solution().asteroidCollision([8, -8]))
