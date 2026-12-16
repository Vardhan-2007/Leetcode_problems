class Solution:
    def isSameAfterReversals(self, num: int) -> bool:
        temp=num
        rev1=0
        while(temp!=0):
            d=temp%10
            rev1=(rev1*10)+d
            temp=temp//10
        rev2=0
        while(rev1!=0):
            d=rev1%10
            rev2=(rev2*10)+d
            rev1=rev1//10
        if rev2==num:
            return True
        else:
            return False