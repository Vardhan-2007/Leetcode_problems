class Solution:
    def categorizeBox(self, length: int, width: int, height: int, mass: int) -> str:
        if (length>=10000 or width>=10000 or height>=1000 or (length*width*height)>=1000000000):
            bulky=True
        else:
            bulky=False
        if mass>=100:
            heavy=True
        else:
            heavy=False
        def fun(bulky,heavy):
            if(bulky==True and heavy==True):
                return "Both"
            elif(bulky==False and heavy==True):
                return "Heavy"
            elif (bulky==True and heavy==False):
                return "Bulky"
            else:
                return "Neither"
        return fun(bulky,heavy)