"""
RECURSION: Complete Code Patterns and Documentation

A comprehensive guide to recursion across multiple levels of complexity:
LEVEL 1: Basic recursion
LEVEL 2: Array/String recursion
LEVEL 3: Linked List recursion
LEVEL 4: Tree recursion ⭐⭐⭐
LEVEL 5: Backtracking ⭐⭐⭐
LEVEL 6: Recursion + Memoization
"""

# ============================================================================
# LEVEL 1: BASIC RECURSION
# ============================================================================

# 1. Factorial
def factorial(n):
    """
    Calculate factorial of n using recursion.
    
    Base Case: factorial(0) = 1 or factorial(1) = 1
    Recursive Case: factorial(n) = n * factorial(n-1)
    
    Time Complexity: O(n)
    Space Complexity: O(n) - due to recursion stack
    
    Example:
        factorial(5) = 5 * 4 * 3 * 2 * 1 = 120
    """
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# 2. Sum
def sum_recursive(arr, index=0):
    """
    Calculate sum of array elements using recursion.
    
    Base Case: index == len(arr) - 1, return arr[index]
    Recursive Case: arr[index] + sum_recursive(arr, index + 1)
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    
    Example:
        sum_recursive([1, 2, 3, 4, 5]) = 15
    """
    if index == len(arr) - 1:
        return arr[index]
    return arr[index] + sum_recursive(arr, index + 1)


# 3. Power
def power(base, exp):
    """
    Calculate base^exp using recursion.
    
    Base Case: exp == 0, return 1
    Recursive Case: base * power(base, exp - 1)
    
    Time Complexity: O(exp)
    Space Complexity: O(exp)
    
    Example:
        power(2, 5) = 32
    """
    if exp == 0:
        return 1
    return base * power(base, exp - 1)


# ============================================================================
# LEVEL 2: ARRAY/STRING RECURSION
# ============================================================================

# 1. Reverse Array
def reverse_array(arr, left=0, right=None):
    """
    Reverse an array using recursion (in-place).
    
    Base Case: left >= right, array is reversed
    Recursive Case: swap arr[left] with arr[right], then recurse
    
    Time Complexity: O(n)
    Space Complexity: O(n) - recursion stack
    
    Example:
        reverse_array([1, 2, 3, 4, 5]) = [5, 4, 3, 2, 1]
    """
    if right is None:
        right = len(arr) - 1
    
    if left >= right:
        return arr
    
    arr[left], arr[right] = arr[right], arr[left]
    return reverse_array(arr, left + 1, right - 1)


# 2. Palindrome Check
def is_palindrome(s, left=0, right=None):
    """
    Check if a string is palindrome using recursion.
    
    Base Case: left >= right, string is palindrome
    Recursive Case: if s[left] == s[right], check remaining string
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    
    Example:
        is_palindrome("racecar") = True
        is_palindrome("hello") = False
    """
    if right is None:
        right = len(s) - 1
    
    if left >= right:
        return True
    
    if s[left] != s[right]:
        return False
    
    return is_palindrome(s, left + 1, right - 1)


# 3. Search in Array
def binary_search_recursive(arr, target, left=0, right=None):
    """
    Binary search using recursion.
    
    Base Case: left > right, target not found
    Recursive Case: Compare target with mid element and recurse
    
    Time Complexity: O(log n)
    Space Complexity: O(log n)
    
    Example:
        binary_search_recursive([1, 3, 5, 7, 9], 5) = 2
    """
    if right is None:
        right = len(arr) - 1
    
    if left > right:
        return -1
    
    mid = (left + right) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] > target:
        return binary_search_recursive(arr, target, left, mid - 1)
    else:
        return binary_search_recursive(arr, target, mid + 1, right)


# ============================================================================
# LEVEL 3: LINKED LIST RECURSION
# ============================================================================

class ListNode:
    """Node class for Linked List"""
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# 1. Reverse Linked List
def reverse_linked_list(head):
    """
    Reverse a linked list using recursion.
    
    Base Case: head is None or head.next is None, return head
    Recursive Case: Reverse remaining list and update pointers
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    
    Example:
        1 -> 2 -> 3 -> None  becomes  3 -> 2 -> 1 -> None
    """
    if not head or not head.next:
        return head
    
    new_head = reverse_linked_list(head.next)
    head.next.next = head
    head.next = None
    
    return new_head


# 2. Traverse Linked List
def traverse_linked_list(head):
    """
    Traverse and print linked list using recursion.
    
    Base Case: head is None, stop
    Recursive Case: Print current node and recurse on next
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    if not head:
        return
    
    print(head.val, end=" -> ")
    traverse_linked_list(head.next)
    print("None")


# ============================================================================
# LEVEL 4: TREE RECURSION ⭐⭐⭐
# ============================================================================

class TreeNode:
    """Node class for Binary Tree"""
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# 1. DFS (Depth-First Search)
def dfs_inorder(root, result=None):
    """
    Inorder DFS traversal (Left -> Root -> Right)
    
    Time Complexity: O(n)
    Space Complexity: O(h) - height of tree
    
    Example: For tree [1, 2, 3], output: [2, 1, 3]
    """
    if result is None:
        result = []
    
    if not root:
        return result
    
    dfs_inorder(root.left, result)
    result.append(root.val)
    dfs_inorder(root.right, result)
    
    return result


def dfs_preorder(root, result=None):
    """
    Preorder DFS traversal (Root -> Left -> Right)
    
    Time Complexity: O(n)
    Space Complexity: O(h)
    
    Example: For tree [1, 2, 3], output: [1, 2, 3]
    """
    if result is None:
        result = []
    
    if not root:
        return result
    
    result.append(root.val)
    dfs_preorder(root.left, result)
    dfs_preorder(root.right, result)
    
    return result


def dfs_postorder(root, result=None):
    """
    Postorder DFS traversal (Left -> Right -> Root)
    
    Time Complexity: O(n)
    Space Complexity: O(h)
    
    Example: For tree [1, 2, 3], output: [2, 3, 1]
    """
    if result is None:
        result = []
    
    if not root:
        return result
    
    dfs_postorder(root.left, result)
    dfs_postorder(root.right, result)
    result.append(root.val)
    
    return result


# 2. Maximum Depth
def max_depth(root):
    """
    Find maximum depth of binary tree.
    
    Base Case: root is None, return 0
    Recursive Case: 1 + max(max_depth(left), max_depth(right))
    
    Time Complexity: O(n)
    Space Complexity: O(h)
    
    Example:
        Tree: 1
             / \
            2   3
        max_depth = 2
    """
    if not root:
        return 0
    
    return 1 + max(max_depth(root.left), max_depth(root.right))


# 3. Tree Diameter
def diameter_of_binary_tree(root):
    """
    Find diameter (longest path between any two nodes).
    
    Time Complexity: O(n)
    Space Complexity: O(h)
    """
    def height(node):
        nonlocal diameter
        if not node:
            return 0
        
        left_height = height(node.left)
        right_height = height(node.right)
        
        diameter = max(diameter, left_height + right_height)
        
        return 1 + max(left_height, right_height)
    
    diameter = 0
    height(root)
    return diameter


# ============================================================================
# LEVEL 5: BACKTRACKING ⭐⭐⭐
# ============================================================================

# 1. Subsets
def subsets(nums):
    """
    Generate all subsets (power set) of nums.
    
    Time Complexity: O(2^n)
    Space Complexity: O(2^n)
    
    Example:
        subsets([1, 2, 3]) = [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]
    """
    result = []
    
    def backtrack(index, current):
        result.append(current[:])
        
        for i in range(index, len(nums)):
            current.append(nums[i])
            backtrack(i + 1, current)
            current.pop()
    
    backtrack(0, [])
    return result


# 2. Permutations
def permutations(nums):
    """
    Generate all permutations of nums.
    
    Time Complexity: O(n! * n)
    Space Complexity: O(n! * n)
    
    Example:
        permutations([1, 2, 3]) = [[1, 2, 3], [1, 3, 2], [2, 1, 3], ...]
    """
    result = []
    
    def backtrack(current, remaining):
        if not remaining:
            result.append(current[:])
            return
        
        for i in range(len(remaining)):
            current.append(remaining[i])
            backtrack(current, remaining[:i] + remaining[i+1:])
            current.pop()
    
    backtrack([], nums)
    return result


# 3. Combination Sum
def combination_sum(candidates, target):
    """
    Find all combinations where sum equals target.
    Candidates can be reused.
    
    Time Complexity: O(N^(T/M)) where N = candidates, T = target, M = min candidate
    Space Complexity: O(T/M)
    
    Example:
        combination_sum([2, 3, 6, 7], 7) = [[2, 2, 3], [7]]
    """
    result = []
    
    def backtrack(index, current, remaining):
        if remaining == 0:
            result.append(current[:])
            return
        
        if remaining < 0 or index == len(candidates):
            return
        
        # Include candidates[index]
        current.append(candidates[index])
        backtrack(index, current, remaining - candidates[index])
        current.pop()
        
        # Exclude candidates[index]
        backtrack(index + 1, current, remaining)
    
    backtrack(0, [], target)
    return result


# 4. N-Queens
def solve_n_queens(n):
    """
    Solve N-Queens problem - place n queens on nxn board.
    
    Time Complexity: O(N!)
    Space Complexity: O(N)
    
    Returns list of board configurations where no queens attack each other.
    """
    result = []
    board = ['.' * n for _ in range(n)]
    cols = set()
    diag1 = set()  # row - col
    diag2 = set()  # row + col
    
    def backtrack(row):
        if row == n:
            result.append(board[:])
            return
        
        for col in range(n):
            if col in cols or (row - col) in diag1 or (row + col) in diag2:
                continue
            
            cols.add(col)
            diag1.add(row - col)
            diag2.add(row + col)
            
            board[row] = '.' * col + 'Q' + '.' * (n - col - 1)
            backtrack(row + 1)
            
            cols.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)
    
    backtrack(0)
    return result


# ============================================================================
# LEVEL 6: RECURSION + MEMOIZATION
# ============================================================================

# 1. Fibonacci with Memoization
def fibonacci_memo(n, memo=None):
    """
    Calculate nth Fibonacci number using memoization.
    
    Base Case: n <= 1
    Recursive Case: fib(n-1) + fib(n-2)
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    
    Without memoization: O(2^n)
    With memoization: O(n)
    
    Example:
        fibonacci_memo(10) = 55
    """
    if memo is None:
        memo = {}
    
    if n in memo:
        return memo[n]
    
    if n <= 1:
        return n
    
    memo[n] = fibonacci_memo(n - 1, memo) + fibonacci_memo(n - 2, memo)
    return memo[n]


# Using decorator for memoization
from functools import lru_cache

@lru_cache(maxsize=None)
def fibonacci_decorator(n):
    """
    Fibonacci using Python's built-in lru_cache decorator.
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    if n <= 1:
        return n
    return fibonacci_decorator(n - 1) + fibonacci_decorator(n - 2)


# 2. Climbing Stairs
def climb_stairs(n, memo=None):
    """
    Number of ways to climb n stairs (1 or 2 steps at a time).
    
    Base Case: n == 0 or n == 1
    Recursive Case: climb_stairs(n-1) + climb_stairs(n-2)
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    
    Example:
        climb_stairs(4) = 5
        Paths: [1,1,1,1], [1,1,2], [1,2,1], [2,1,1], [2,2]
    """
    if memo is None:
        memo = {}
    
    if n in memo:
        return memo[n]
    
    if n <= 2:
        return n
    
    memo[n] = climb_stairs(n - 1, memo) + climb_stairs(n - 2, memo)
    return memo[n]


# 3. Dynamic Programming Problems
def coin_change(coins, amount, memo=None):
    """
    Minimum number of coins to make the amount.
    
    Base Case: amount == 0
    Recursive Case: min(coin_change(amount - coin)) + 1
    
    Time Complexity: O(amount * len(coins))
    Space Complexity: O(amount)
    
    Example:
        coin_change([1, 2, 5], 5) = 1 (one 5-coin)
        coin_change([2], 3) = -1 (impossible)
    """
    if memo is None:
        memo = {}
    
    if amount in memo:
        return memo[amount]
    
    if amount == 0:
        return 0
    if amount < 0:
        return -1
    
    min_coins = float('inf')
    for coin in coins:
        result = coin_change(coins, amount - coin, memo)
        if result >= 0:
            min_coins = min(min_coins, result + 1)
    
    memo[amount] = min_coins if min_coins != float('inf') else -1
    return memo[amount]


def word_break(s, word_dict, memo=None):
    """
    Check if string can be segmented into dictionary words.
    
    Time Complexity: O(n^2)
    Space Complexity: O(n)
    
    Example:
        word_break("leetcode", ["leet", "code"]) = True
    """
    if memo is None:
        memo = {}
    
    if s in memo:
        return memo[s]
    
    if not s:
        return True
    
    for i in range(1, len(s) + 1):
        if s[:i] in word_dict and word_break(s[i:], word_dict, memo):
            memo[s] = True
            return True
    
    memo[s] = False
    return False


# ============================================================================
# TESTING AND EXAMPLES
# ============================================================================

if __name__ == "__main__":
    print("=" * 70)
    print("RECURSION: CODE PATTERNS AND DOCUMENTATION")
    print("=" * 70)
    
    # LEVEL 1: Basic Recursion
    print("\nLEVEL 1: BASIC RECURSION")
    print("-" * 70)
    print(f"factorial(5) = {factorial(5)}")
    print(f"sum_recursive([1, 2, 3, 4, 5]) = {sum_recursive([1, 2, 3, 4, 5])}")
    print(f"power(2, 5) = {power(2, 5)}")
    
    # LEVEL 2: Array/String Recursion
    print("\nLEVEL 2: ARRAY/STRING RECURSION")
    print("-" * 70)
    arr = [1, 2, 3, 4, 5]
    print(f"reverse_array([1, 2, 3, 4, 5]) = {reverse_array(arr)}")
    print(f"is_palindrome('racecar') = {is_palindrome('racecar')}")
    print(f"binary_search_recursive([1, 3, 5, 7, 9], 5) = {binary_search_recursive([1, 3, 5, 7, 9], 5)}")
    
    # LEVEL 4: Tree Recursion
    print("\nLEVEL 4: TREE RECURSION")
    print("-" * 70)
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    print(f"max_depth(tree) = {max_depth(root)}")
    print(f"inorder traversal = {dfs_inorder(root)}")
    
    # LEVEL 5: Backtracking
    print("\nLEVEL 5: BACKTRACKING")
    print("-" * 70)
    print(f"subsets([1, 2, 3]) = {subsets([1, 2, 3])}")
    print(f"combination_sum([2, 3, 6, 7], 7) = {combination_sum([2, 3, 6, 7], 7)}")
    
    # LEVEL 6: Recursion + Memoization
    print("\nLEVEL 6: RECURSION + MEMOIZATION")
    print("-" * 70)
    print(f"fibonacci_memo(10) = {fibonacci_memo(10)}")
    print(f"climb_stairs(4) = {climb_stairs(4)}")
    print(f"coin_change([1, 2, 5], 5) = {coin_change([1, 2, 5], 5)}")
