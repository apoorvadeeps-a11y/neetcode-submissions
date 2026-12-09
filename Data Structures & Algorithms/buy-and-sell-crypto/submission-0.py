class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minprice=float("inf")
        maxpro= 0
        for i in prices:
            if i<minprice:
                minprice=i
            else:
                profit=i-minprice
                if profit>maxpro:
                    maxpro=profit
        return maxpro

            
                


            
        
       
            

        