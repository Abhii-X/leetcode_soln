class Solution:
    def numOfBurgers(self, tomatoSlices: int, cheeseSlices: int) -> list[int]:
        x=eval("(tomatoSlices-2*cheeseSlices)//2")
        y=eval("cheeseSlices-x")
        if  tomatoSlices%2!=0:
            return []
        if x>=0 and y>=0:
            return [x,y]
        else:
            return []
