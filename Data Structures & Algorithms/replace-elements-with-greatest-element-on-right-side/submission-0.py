class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        if len(arr) > 1:
            seed = len(arr) - 1
            og = arr[-1]

            while seed > 0:
                index = seed - 1

                while index >= 0 and og >= arr[index]:
                    arr[index] = og
                    index -= 1

                if index >= 0:
                    temp = arr[index]
                    arr[index] = og
                    og = temp
                    seed = index
                else:
                    break

        arr[-1] = -1
        return arr