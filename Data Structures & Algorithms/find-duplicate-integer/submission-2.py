class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        
        # # naive - O(n) time, O(n) space
        # seen = set()
        # for i in range(len(nums)):
        #     if nums[i] in seen: return nums[i]
        #     else: seen.add(nums[i])

        # O(n) time, O(1) memory
        #     holy heck this is not intuitive
        #     floyd's alg, fast-slow
        
        slow = fast = nums[0]

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast: break
        
        # now we start new ptr at start
        start = nums[0]
        while start != slow:
            start = nums[start]
            slow = nums[slow]
        
        # they are equal, return value!
        return start
        

