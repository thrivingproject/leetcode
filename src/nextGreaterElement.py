from Tester import Tester


class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        answer = []  # Next greater elements
        for num in nums1:
            # Safe cus nums1 is subset of nums2
            j = nums2.index(num)

            # Determine the next greater element of nums2[j] in nums2
            nge = None
            # Go throught the rest of the numbers in nums2
            for j2 in range(j + 1, len(nums2)):
                if nums2[j2] > num:
                    nge = nums2[j2]
                    break

            #  If there is no next greater element, then the answer for this query is -1.
            answer.append(nge if nge else -1)
        return answer


if __name__ == "__main__":
    t = Tester()
    t.expect(
        [-1, 3, -1],
        Solution().nextGreaterElement(
            nums1=[4, 1, 2],
            nums2=[1, 3, 4, 2],
        ),
    )
