class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        self.k=k
        self.nums=nums

        

    def add(self, val: int) -> int:
        self.nums.append(val)
        self.nums.sort()
        lent=len(self.nums)
        ans=lent-self.k
        return self.nums[ans]
        


# Your KthLargest object will be instantiated and called as such:
# obj = KthLargest(k, nums)
# param_1 = obj.add(val)