class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        s=[]
        for i in asteroids:
            al=True
            while i<0 and s and s[-1]>0:
                if abs(i)>s[-1]:
                    s.pop()
                elif s[-1]==abs(i):
                    s.pop()
                    al=False
                    break
                else:
                    al=False
                    break
            if al:
                s.append(i)
        return s