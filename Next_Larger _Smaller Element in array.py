def nextGreaterElement(arr):
    """
    Find next greater element for each element in array
    Time: O(n), Space: O(n)
    """
    n = len(arr)
    result = [-1] * n
    stack = [] # stores indices

    # Traverse from right to left
    for i in range(n - 1, -1, -1):
        # Pop smaller or equal elements
        while stack and arr[stack[-1]] <= arr[i]:
            stack.pop()

        # If stack not empty, top is next greater
        if stack:
            result[i] = arr[stack[-1]]

        # Push current index
        stack.append(i)

    return result

# Test: arr = [4, 5, 2, 25]
# Output: [5, 25, 25, -1]
def nextSmallerElement(arr):
    """
    Find next smaller element for each element in array
    Time: O(n), Space: O(n)
    """
    n = len(arr)
    result = [-1] * n
    stack = [] # stores indices

    # Traverse from right to left
    for i in range(n - 1, -1, -1):
        # Pop greater or equal elements
        while stack and arr[stack[-1]] >= arr[i]:
            stack.pop()

        # If stack not empty, top is next smaller
        if stack:
            result[i] = arr[stack[-1]]

        # Push current index
        stack.append(i)

    return result

# Test: arr = [4, 5, 2, 25]
# Output: [2, 2, -1, -1]
