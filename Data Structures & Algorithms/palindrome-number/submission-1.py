class Solution:
    def isPalindrome(self, x: int) -> bool:
        new_num = []
        n = abs(x)
        while n > 0:
            new_num.append(n%10)
            n = n // 10
        print(new_num)
        if new_num == []:
            return True
        reverse = 0
        for a in new_num:
            reverse = reverse * 10 + a
        return reverse == x