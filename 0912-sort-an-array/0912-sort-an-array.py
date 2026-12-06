class Solution(object):
    def sortArray(self, nums):

        RUN = 32
        n = len(nums)

        # Insertion Sort
        def insertion_sort(left, right):
            for i in range(left + 1, right + 1):
                key = nums[i]
                j = i - 1

                while j >= left and nums[j] > key:
                    nums[j + 1] = nums[j]
                    j -= 1

                nums[j + 1] = key

        # Merge Sort
        def merge(left, mid, right):
            temp = []
            i = left
            j = mid + 1

            while i <= mid and j <= right:
                if nums[i] <= nums[j]:
                    temp.append(nums[i])
                    i += 1
                else:
                    temp.append(nums[j])
                    j += 1

            while i <= mid:
                temp.append(nums[i])
                i += 1

            while j <= right:
                temp.append(nums[j])
                j += 1

            nums[left:right + 1] = temp

        # Sort small chunks
        for start in range(0, n, RUN):
            end = min(start + RUN - 1, n - 1)
            insertion_sort(start, end)

        # Merge sorted chunks
        size = RUN

        while size < n:
            for left in range(0, n, 2 * size):
                mid = min(left + size - 1, n - 1)
                right = min(left + 2 * size - 1, n - 1)

                if mid < right:
                    merge(left, mid, right)

            size *= 2

        return nums