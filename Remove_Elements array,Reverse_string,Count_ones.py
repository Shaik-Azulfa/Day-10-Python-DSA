# Day 10/90 - Array Problems

# 1. Remove Elements from Array
# Problem: Remove all instances of val in-place. Return new length.

def removeElement(nums, val):
    """
    Two pointer approach
    i = slow pointer for position of next valid element
    j = fast pointer to scan array
    """
    i = 0
    for j in range(len(nums)):
        if nums[j]!= val:
            nums[i] = nums[j]
            i += 1
    return i

# Test
nums1 = [3,2,2,3]
k1 = removeElement(nums1, 3)
print(k1) # Output: 2
print(nums1[:k1]) # Output: [2, 2]

nums2 = [0,1,2,2,3,0,4,2]
k2 = removeElement(nums2, 2)
print(k2) # Output: 5
print(nums2[:k2]) # Output: [0,1,3,0,4]

# Time: O(n), Space: O(1)

# 2. Count Number of 1s in Array
# Problem: Count total occurrences of 1 in given array

def countOnes(arr):
    """
    Linear scan and count
    """
    count = 0
    for num in arr:
        if num == 1:
            count += 1
    return count

# Test
arr1 = [0, 1, 1, 0, 1, 0, 1, 1]
print(countOnes(arr1)) # Output: 5

arr2 = [1, 1, 1, 1]
print(countOnes(arr2)) # Output: 4

# Pythonic one-liner: return arr.count(1)
# Time: O(n), Space: O(1)

# For sorted binary array [0,0,1,1,1] use binary search -> O(log n)
def reverseString(s):
    left, right = 0, len(s) - 1
    while left < right:
        s[left], s[right] = s[right], s[left]
        left += 1
        right -= 1
    return s

# Test
s = ["h","e","l","l","o"]
print(reverseString(s)) # Output: ["o","l","l","e","h"]

# Pythonic one-liner: return s[::-1]
