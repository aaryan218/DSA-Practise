class Solution(object):
    def sortColors(self, arr):
        def quickSort(low, high):
            if low < high:
                pivot = arr[high]
                i = low

                for j in range(low, high):
                    if arr[j] <= pivot:
                        arr[i], arr[j] = arr[j], arr[i]
                        i += 1

                arr[i], arr[high] = arr[high], arr[i]

                quickSort(low, i - 1)
                quickSort(i + 1, high)

        quickSort(0, len(arr) - 1)