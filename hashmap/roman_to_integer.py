class Solution:
    def romanToInt(self, s: str) -> int:
        a = 0
        b = {"I":1,"V":5,"X":10,"L":50,"C":100,"D":500,"M":1000}
        for i in range(0,len(s)-1):
            if(s[i] < s[i+1]):
                a = a - b[s[i]]
            else: a = a + b[s[i]] 
        a =a + b[s[len(s)-1]]    
        return a