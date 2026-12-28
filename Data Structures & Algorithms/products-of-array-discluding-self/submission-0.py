class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left_product = [1]
        right_product = [1]
        for i in range(len(nums)):
            left_product.append(left_product[i]*nums[i])
            right_product.append(right_product[i]*nums[len(nums)-1-i])
        result=[]
        for i in range(len(nums)):
            result.append(left_product[i]*right_product[len(nums)-i-1])
        return result