class Solution(object):
    def maxProfit(self, prices):
       min_p=prices[0]
       max_p=0
       for i in prices:
        if i<min_p:
            min_p=i
        b=i-min_p
        if b>max_p:
            max_p=b
       return max_p
          
   
       

        


        