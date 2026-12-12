class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        freq = {}
        for i in nums:
            freq[i] = freq.get(i,0) +1
        
        res = []
        for num, count in freq.items():
            if count > len(nums)//3:
                res.append(num)
        return res