class Solution:
    def findDelayedArrivalTime(self, arrivalTime: int, delayedTime: int) -> int:
       return (arrivalTime+delayedTime)-24 if arrivalTime+delayedTime>=24 else arrivalTime+delayedTime 