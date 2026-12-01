class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        digits.reverse()
        digits[0]+=1
        for i in range(len(digits)):
            if digits[i]==10:
                digits[i]=0
                if i==len(digits)-1:
                    digits.append(1)
                else:
                    digits[i+1]+=1
            else:
                break
        digits.reverse()
        return digits
