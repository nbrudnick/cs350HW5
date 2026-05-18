#CS350HW5
#Nikki Rudnick, 4/7/2026
#PSU CS350 
#shortest path triangle

'''Constraints:
You are given an m x n integer matrix called matrix with the following two properties:
Each row is sorted in non-decreasing order.
The first integer of each row is greater than the last integer of the previous row.
Given an integer target, return true if target is in matrix, or false otherwise.

m == matrix.legnth
n == matric[i].legnth
1 <= m, n <= 100
-10^4 <= matrix[i][j]
target <= 10^4

You must write a solution in O(lg(m * n)) time complexity. 
'''

'''GOAL: Given an integer target, return true if target is in matrix, or false otherwise.'''

def main(): 
    test1 = [ 
        [1, 3, 5, 7],
        [10, 11, 16, 20],
        [23, 30, 34, 60],
    ]
    target1 = 3# Expected: True

    # Standard Case: Target does not exist
    test2 = [
        [1, 3, 5, 7],
        [10, 11, 16, 20],
        [23, 30, 34, 60],
    ]
    target2 = 13 # Expected: False

    # Edge Case: Single element (Target Found)
    test3 = [[5]]
    target3 = 5 # Expected: True

    # Edge Case: Single element (Target Not Found)
    test4 = [[5]]
    target4 = 2 # Expected: False

    # Edge Case: Target is the very first or very last element
    test5 = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    target5 = 1 # Expected: True
    test6 = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    target6 = 9   # Expected: True

    # Edge Case: Target is larger than the entire matrix
    test7 = [
        [1, 5, 9],
        [11, 15, 20]
    ]
    target7 = 30 # Expected: False

    # Edge Case: Single Row / Single Column
    test8 = [[1, 3, 5, 7, 9]]
    target8 = 7 # Expected: True

    test9 = [[1], [3], [5], [7], [9]]
    target9 = 4 # Expected: False

    # Edge Case: Matrix with negative numbers
    test10 = [
        [-10, -8, -5],
        [-2, 0, 3],
        [7, 10, 15]
    ]
    target10 = -8 # Expected: True

    test_input = [test1, test2, test3, test4, test5, test6, test7, test8, test9, test10]
    test_target = [target1, target2, target3, target4, target5, target6, target7, target8, target9, target10]
    test_ans = [
        True,   # test1: 3 is in the matrix
        False,  # test2: 13 is missing
        True,   # test3: 5 is the only element
        False,  # test4: 2 is missing from [5]
        True,   # test5: 1 is the first element
        True,   # test6: 9 is the last element
        False,  # test7: 30 is out of bounds (high)
        True,   # test8: 7 is in the single row
        False,  # test9: 4 is missing from the single column
        True    # test10: -8 is in the negative matrix
    ]

    i = 0
    for i in range(len(test_input)):

        #print("test", i, ":", test_input[i])
        ans = search_matrix_good(test_input[i], test_target[i])
        #print("shortest sum path", i, ":", temp)
        #print("shortest sum", i, ":", my_sum)

        #print("correct shortest sum path", i, ":", row)
        print("test", i + 1, ":")
        if ans == test_ans[i]:
            print(ans)
            print("GOOD")
        else:
            print(ans)
            print("BAD")
        #i += 1
    return

def search_matrix_good(matrix, target):
    if not matrix or not matrix[0]:
        return False

    rows = len(matrix)
    cols = len(matrix[0])
    
    # Define the range for binary search across the entire matrix
    low = 0
    high = (rows * cols) - 1

    while low <= high:
        mid = (low + high) // 2
        
        # Map the 1D 'mid' index to 2D row and column
        mid_val = matrix[mid // cols][mid % cols]

        if mid_val == target:
            return True
        elif mid_val < target:
            low = mid + 1
        else:
            high = mid - 1
            
    return False

def search_matrix(input, target):
    i = 1
    for i in range(len(input)):
        if target < input[i][0]:
            return binary_search_wrapper(input[i-1], len(input[i-1]), target)
        i += 1
    return False

def binary_search_wrapper(data, n, target):
    if not data: return False

    low = 0
    high = n-1
    return binary_search(data, low, high, target)

def binary_search(data, low, high, target):
    mid = (low+high)//2

    if data[mid] == target:
        return True
    
    if data[low] == data[high]:
        return False
#check if target is in the left or right list
    if target < data[mid]:#if target is in the left 
        return binary_search(data, low, mid, target)#check the left list
    else:#if target is in the right
        return binary_search(data, mid+1, high, target)#check the right list

if __name__ == "__main__":
    main()