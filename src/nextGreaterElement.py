from Tester import Tester


class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        """Build nexter greater element list for nums2, then for each number in
        nums2, find the index of that num in nums2, then get the nge from nums2
        nge list
        """
        nums2_mapping = {}  # nums2 num -> index mapping
        nums2_nge = [-1] * len(nums2)  # Next greater element list for nums2
        stack = []  # To hold next greater elements

        # Iterate over nums2 in reverse to build nums2 nge list
        for i in range(len(nums2) - 1, -1, -1):
            while stack:
                # Pop all numbers less than this number
                if stack[-1] <= nums2[i]:
                    stack.pop()
                else:
                    nums2_nge[i] = stack[-1]
                    break
            # Always add element to stack so next (previous) number can check it
            stack.append(nums2[i])
            # Also build nums2 num to index mapping
            nums2_mapping[nums2[i]] = i

        # Get index of num in nums2, then get that that numbers next greatest el
        return [nums2_nge[nums2_mapping[num]] for num in nums1]


if __name__ == "__main__":
    t = Tester()
    t.expect(
        [-1, 3, -1],
        Solution().nextGreaterElement(
            nums1=[4, 1, 2],
            nums2=[1, 3, 4, 2],
        ),
    )
