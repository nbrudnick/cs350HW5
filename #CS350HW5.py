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
    test2 = [
        [1, 3, 5, 7],
        [10, 11, 16, 20],
        [23, 30, 34, 60],
    ]
    '''test3 = [
        [6, -1, -1, -1],
        [2, 1, -1, -1],
        [4, 1, 1, -1],
        [1, 10, 9, 6],
    ]
    test4 = [
        [3, -1, -1, -1],
        [2, 4, -1, -1],
        [7, 2, 1, -1],
        [4, 10, 1, 6],
    ]'''

    test_input = [test1, test2]
    test_target = [3, 13]
    test_ans = [True, False]

    i = 0
    for i in range(len(test_input)):

        #print("test", i, ":", test_input[i])
        ans = search_matrix(test_input[i], test_target[i])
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
        i += 1
    return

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