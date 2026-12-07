class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        # Store the total number of elements in the input array
        n = len(nums)
        # Calculate the sum of the initial window consisting of the first k elements
        cur_sum = sum(nums[:k])
        # Set the initial maximum average using the first window's sum
        max_avg = cur_sum / k
        # Slide the window one element at a time from index k to the end of the array
        for i in range(k, n):
            # Add the new element entering the right side of the window
            cur_sum += nums[i]
            # Subtract the old element leaving the left side of the window
            cur_sum -= nums[i-k]
            # Compute the average for the updated window
            avg = cur_sum / k
            # Update the overall maximum average if the current window's average is higher
            max_avg = max(max_avg, avg)
        # Return the highest subarray average found
        return max_avg
