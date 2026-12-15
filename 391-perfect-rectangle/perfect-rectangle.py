class Solution:
    def isRectangleCover(self, rectangles: list[list[int]]) -> bool:
        min_x = min_y = float("inf")
        max_x = max_y = float("-inf")
        total_area = 0
        corners = set()

        for x1, y1, x2, y2 in rectangles:
            if x1 < min_x: min_x = x1
            if y1 < min_y: min_y = y1
            if x2 > max_x: max_x = x2
            if y2 > max_y: max_y = y2

            total_area += (x2 - x1) * (y2 - y1)

            for pt in ((x1, y1), (x1, y2), (x2, y1), (x2, y2)):
                if pt in corners:
                    corners.remove(pt)
                else:
                    corners.add(pt)

        bounding_corners = {
            (min_x, min_y),
            (min_x, max_y),
            (max_x, min_y),
            (max_x, max_y),
        }

        return (
            corners == bounding_corners
            and total_area == (max_x - min_x) * (max_y - min_y)
        )
