class Solution:
    def minPartitions(self, n: str) -> int:
        nums = [int(num) for num in n]
        """The digits of the string"""
        count = 0
        """Partitions"""

        while True:
            did = False
            """Did a partition?"""
            for i, num in enumerate(nums):
                if num:
                    nums[i] -= 1
                    did = True

            if did:
                count += 1
            else:
                break

        return count


if __name__ == "__main__":
    print(Solution().minPartitions(n="27346209830709182346"))
