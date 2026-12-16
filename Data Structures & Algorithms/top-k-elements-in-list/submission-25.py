class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count_dict = {}

        for n in nums:
            count_dict[n] = count_dict.get(n, 0) + 1
        
        modified_dict = list(reversed(dict(sorted(count_dict.items(), key=lambda item: item[1]))))

        new_list = []

        for i in range(k):
            new_list.append(modified_dict[i])

        return new_list

        