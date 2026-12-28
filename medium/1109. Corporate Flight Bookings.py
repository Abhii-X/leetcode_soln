class Solution:
    def corpFlightBookings(self, bookings: list[list[int]], n: int) -> list[int]:
        
        arr = [0] * (n + 1)

        for i in range(len(bookings)):

            l = bookings[i][0] - 1
            r = bookings[i][1] - 1
            seats = bookings[i][2]

            arr[l] += seats
            arr[r + 1] -= seats


        for i in range(1 , n):

            arr[i] += arr[i - 1]


        return arr[:n]
