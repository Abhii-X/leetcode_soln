class Solution:
    def computeArea(self, ax1: int, ay1: int, ax2: int, ay2: int, bx1: int, by1: int, bx2: int, by2: int) -> int:
        
        l1 = (ax1 - ax2)
        b1 = (ay1 - ay2)

        l2 = (bx1 - bx2)
        b2 = (by1 - by2)

        area1 = l1 * b1
        area2 = l2 * b2

        common_l = max(0, min(ax2, bx2) - max(ax1, bx1))
        common_b = max(0, min(ay2, by2) - max(ay1, by1))

        common_area = common_l * common_b

        tot_area =  (area1 + area2) - common_area

        return tot_area
