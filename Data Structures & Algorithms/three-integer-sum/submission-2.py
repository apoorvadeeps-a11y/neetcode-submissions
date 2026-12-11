class Solution:
    def threeSum(self, num: List[int]) -> List[List[int]]:
        num.sort()
        ans=[]
        for i in range(len(num)-2):
            if i>0 and num[i]==num[i-1]:
                continue
            j=i+1
            k=len(num)-1
            while j<k:
                if num[i]+num[j]+num[k]<0:
                    j+=1
                elif num[i]+num[j]+num[k]>0:
                    k-=1
                else:
                    x=[num[i],num[j],num[k]]
                    j+=1
                    k-=1
                    while j<k and num[j]==num[j-1]:
                        j+=1
                    while j<k and num[k]==num[k+1]:
                        k-=1
                    ans.append(x) 
        return ans
        