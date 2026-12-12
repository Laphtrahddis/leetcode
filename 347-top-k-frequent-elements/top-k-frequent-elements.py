class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count = {}
        for index, number in enumerate(nums):
            count[number] = count.get(number, 0) + 1
            # if number not in count:
            #     count[number] = 1
            # else: 
            #     count[number] = count.get(number, 0) + 1
        # sort(count, count.value)
        # maxKey = max(count, key=count.get)
        returnArr = []
        for i in range(k):
            maxKey = max(count, key=count.get)
            returnArr.append(maxKey)
            count.pop(maxKey)
            # returnArr = []
            # returnArr.append(count[max]) somehow see max count in count, append it, pop it from count, and then the loop runs again making return Arr complete
        return returnArr
