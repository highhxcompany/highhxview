export interface Example {
  id: string;
  name: string;
  language: string;
  algorithm: string;
  category: string;
  code: string;
}

export const EXAMPLES: Example[] = [
  // Sorting
  { id:"bubble",name:"Bubble Sort",language:"python",algorithm:"bubble_sort",category:"Sorting",
    code:`def bubble_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr
arr = [64, 34, 25, 12, 22, 11, 90]
print(bubble_sort(arr))`},
  { id:"selection",name:"Selection Sort",language:"python",algorithm:"selection_sort",category:"Sorting",
    code:`def selection_sort(arr):
    for i in range(len(arr)):
        min_idx = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr
print(selection_sort([29, 10, 14, 37, 13, 5, 21]))`},
  { id:"insertion",name:"Insertion Sort",language:"python",algorithm:"insertion_sort",category:"Sorting",
    code:`def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr
print(insertion_sort([12, 11, 13, 5, 6]))`},
  { id:"merge",name:"Merge Sort",language:"python",algorithm:"merge_sort",category:"Sorting",
    code:`def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    result.extend(left[i:]); result.extend(right[j:])
    return result
print(merge_sort([38, 27, 43, 3, 9, 82, 10]))`},
  { id:"quick",name:"Quick Sort",language:"python",algorithm:"quick_sort",category:"Sorting",
    code:`def quick_sort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)
        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)

def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i+1], arr[high] = arr[high], arr[i+1]
    return i + 1
arr = [10, 7, 8, 9, 1, 5]
quick_sort(arr, 0, len(arr)-1)
print(arr)`},
  { id:"heap",name:"Heap Sort",language:"python",algorithm:"heap_sort",category:"Sorting",
    code:`def heap_sort(arr):
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)
    return arr

def heapify(arr, n, i):
    largest = i
    l = 2 * i + 1
    r = 2 * i + 2
    if l < n and arr[l] > arr[largest]: largest = l
    if r < n and arr[r] > arr[largest]: largest = r
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)
print(heap_sort([12, 11, 13, 5, 6, 7]))`},
  { id:"counting",name:"Counting Sort",language:"python",algorithm:"counting_sort",category:"Sorting",
    code:`def counting_sort(arr):
    max_val = max(arr)
    count = [0] * (max_val + 1)
    for v in arr: count[v] += 1
    for i in range(1, max_val + 1): count[i] += count[i-1]
    output = [0] * len(arr)
    for v in reversed(arr):
        output[count[v] - 1] = v
        count[v] -= 1
    return output
print(counting_sort([4, 2, 2, 8, 3, 3, 1]))`},
  { id:"radix",name:"Radix Sort",language:"python",algorithm:"radix_sort",category:"Sorting",
    code:`def radix_sort(arr):
    max_val = max(arr)
    exp = 1
    while max_val // exp > 0:
        counting_sort_exp(arr, exp)
        exp *= 10
    return arr

def counting_sort_exp(arr, exp):
    n = len(arr)
    output = [0] * n
    count = [0] * 10
    for i in arr: count[(i // exp) % 10] += 1
    for i in range(1, 10): count[i] += count[i-1]
    for i in reversed(arr):
        output[count[(i // exp) % 10] - 1] = i
        count[(i // exp) % 10] -= 1
    arr[:] = output
print(radix_sort([170, 45, 75, 90, 802, 24, 2, 66]))`},
  { id:"bucket",name:"Bucket Sort",language:"python",algorithm:"bucket_sort",category:"Sorting",
    code:`def bucket_sort(arr):
    n = len(arr)
    buckets = [[] for _ in range(n)]
    for v in arr:
        buckets[int(v * n)].append(v)
    for i in range(n):
        buckets[i] = sorted(buckets[i])
    return [x for b in buckets for x in b]
print(bucket_sort([0.78, 0.17, 0.39, 0.26, 0.72, 0.94, 0.21]))`},
  // Search
  { id:"linear",name:"Linear Search",language:"python",algorithm:"linear_search",category:"Search",
    code:`def linear_search(arr, target):
    for i, val in enumerate(arr):
        if val == target:
            return i
    return -1
arr = [5, 3, 8, 1, 9, 2, 7, 4]
print(linear_search(arr, 9))`},
  { id:"binary",name:"Binary Search",language:"python",algorithm:"binary_search",category:"Search",
    code:`def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target: return mid
        elif arr[mid] < target: left = mid + 1
        else: right = mid - 1
    return -1
arr = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
print(binary_search(arr, 23))`},
  // Recursion
  { id:"factorial",name:"Factorial",language:"python",algorithm:"factorial",category:"Recursion",
    code:`def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)
print(factorial(5))`},
  { id:"fibonacci",name:"Fibonacci",language:"python",algorithm:"fibonacci",category:"Recursion",
    code:`def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)
for i in range(7):
    print(f"fib({i}) = {fibonacci(i)}")`},
  { id:"hanoi",name:"Tower of Hanoi",language:"python",algorithm:"tower_of_hanoi",category:"Recursion",
    code:`def hanoi(n, src, tgt, aux):
    if n == 0: return
    hanoi(n - 1, src, aux, tgt)
    print(f"Move disk {n}: {src} → {tgt}")
    hanoi(n - 1, aux, tgt, src)
hanoi(3, 'A', 'C', 'B')`},
  { id:"subsets",name:"Generate Subsets",language:"python",algorithm:"subsets",category:"Recursion",
    code:`def subsets(nums):
    result = []
    def backtrack(start, current):
        result.append(current[:])
        for i in range(start, len(nums)):
            current.append(nums[i])
            backtrack(i + 1, current)
            current.pop()
    backtrack(0, [])
    return result
print(subsets([1, 2, 3]))`},
  { id:"permutations",name:"Permutations",language:"python",algorithm:"permutations",category:"Recursion",
    code:`def permutations(nums):
    result = []
    def backtrack(current, remaining):
        if not remaining:
            result.append(current[:])
            return
        for i, v in enumerate(remaining):
            current.append(v)
            backtrack(current, remaining[:i] + remaining[i+1:])
            current.pop()
    backtrack([], nums)
    return result
print(permutations([1, 2, 3]))`},
  { id:"combination_sum",name:"Combination Sum",language:"python",algorithm:"combination_sum",category:"Recursion",
    code:`def combination_sum(candidates, target):
    result = []
    def backtrack(start, current, remaining):
        if remaining == 0:
            result.append(current[:])
            return
        for i in range(start, len(candidates)):
            if candidates[i] > remaining: break
            current.append(candidates[i])
            backtrack(i, current, remaining - candidates[i])
            current.pop()
    backtrack(0, [], target)
    return result
print(combination_sum([2, 3, 6, 7], 7))`},
  { id:"n_queens",name:"N-Queens",language:"python",algorithm:"n_queens",category:"Recursion",
    code:`def n_queens(n):
    solutions = []
    def is_safe(placed, row, col):
        for r, c in placed:
            if c == col or abs(r - row) == abs(c - col):
                return False
        return True
    def solve(row, placed):
        if row == n:
            solutions.append(placed[:])
            return
        for col in range(n):
            if is_safe(placed, row, col):
                placed.append((row, col))
                solve(row + 1, placed)
                placed.pop()
    solve(0, [])
    return solutions
print(f"{len(n_queens(4))} solutions for 4-Queens")`},
  // Two Pointer
  { id:"two_sum_ii",name:"Two Sum II",language:"python",algorithm:"two_sum_ii",category:"Two Pointer",
    code:`def two_sum_ii(numbers, target):
    left, right = 0, len(numbers) - 1
    while left < right:
        s = numbers[left] + numbers[right]
        if s == target: return [left + 1, right + 1]
        elif s < target: left += 1
        else: right -= 1
    return []
print(two_sum_ii([2, 7, 11, 15], 9))`},
  { id:"trapping_rain",name:"Trapping Rain Water",language:"python",algorithm:"trapping_rain_water",category:"Two Pointer",
    code:`def trap(height):
    left, right = 0, len(height) - 1
    left_max = right_max = water = 0
    while left < right:
        if height[left] <= height[right]:
            if height[left] >= left_max: left_max = height[left]
            else: water += left_max - height[left]
            left += 1
        else:
            if height[right] >= right_max: right_max = height[right]
            else: water += right_max - height[right]
            right -= 1
    return water
print(trap([0,1,0,2,1,0,1,3,2,1,2,1]))`},
  { id:"container",name:"Container With Water",language:"python",algorithm:"container_with_water",category:"Two Pointer",
    code:`def max_area(height):
    left, right = 0, len(height) - 1
    max_water = 0
    while left < right:
        water = min(height[left], height[right]) * (right - left)
        max_water = max(max_water, water)
        if height[left] < height[right]: left += 1
        else: right -= 1
    return max_water
print(max_area([1,8,6,2,5,4,8,3,7]))`},
  { id:"move_zeroes",name:"Move Zeroes",language:"python",algorithm:"move_zeroes",category:"Two Pointer",
    code:`def move_zeroes(nums):
    write = 0
    for read in range(len(nums)):
        if nums[read] != 0:
            nums[write], nums[read] = nums[read], nums[write]
            write += 1
    return nums
print(move_zeroes([0, 1, 0, 3, 12]))`},
  { id:"three_sum",name:"3Sum",language:"python",algorithm:"three_sum",category:"Two Pointer",
    code:`def three_sum(nums):
    nums.sort()
    result = []
    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i-1]: continue
        left, right = i + 1, len(nums) - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total == 0:
                result.append([nums[i], nums[left], nums[right]])
                left += 1; right -= 1
            elif total < 0: left += 1
            else: right -= 1
    return result
print(three_sum([-1, 0, 1, 2, -1, -4]))`},
  // Sliding Window
  { id:"max_sum",name:"Max Sum Subarray",language:"python",algorithm:"max_sum_subarray",category:"Sliding Window",
    code:`def max_sum_subarray(arr, k):
    window_sum = sum(arr[:k])
    max_sum = window_sum
    for i in range(k, len(arr)):
        window_sum += arr[i] - arr[i - k]
        max_sum = max(max_sum, window_sum)
    return max_sum
print(max_sum_subarray([2, 1, 5, 1, 3, 2], 3))`},
  { id:"longest_sub",name:"Longest Substring",language:"python",algorithm:"longest_substring",category:"Sliding Window",
    code:`def length_of_longest_substring(s):
    char_set = set()
    left = max_len = 0
    for right in range(len(s)):
        while s[right] in char_set:
            char_set.remove(s[left]); left += 1
        char_set.add(s[right])
        max_len = max(max_len, right - left + 1)
    return max_len
print(length_of_longest_substring("abcabcbb"))`},
  { id:"min_window",name:"Minimum Window",language:"python",algorithm:"minimum_window",category:"Sliding Window",
    code:`from collections import Counter
def minimum_window(s, t):
    need = Counter(t)
    window = {}
    formed = left = 0
    min_len = float('inf'); result = ""
    for right in range(len(s)):
        c = s[right]; window[c] = window.get(c, 0) + 1
        if c in need and window[c] == need[c]: formed += 1
        while formed == len(need):
            if right - left + 1 < min_len:
                min_len = right - left + 1; result = s[left:right+1]
            lc = s[left]; window[lc] -= 1
            if lc in need and window[lc] < need[lc]: formed -= 1
            left += 1
    return result
print(minimum_window("ADOBECODEBANC", "ABC"))`},
  // Stack
  { id:"stack",name:"Stack Operations",language:"python",algorithm:"stack_ops",category:"Stack",
    code:`class Stack:
    def __init__(self):
        self.items = []
    def push(self, item): self.items.append(item)
    def pop(self): return self.items.pop()
    def peek(self): return self.items[-1]
s = Stack()
s.push(10); s.push(20); s.push(30)
s.pop(); s.push(40)
print(s.peek())`},
  { id:"valid_parens",name:"Valid Parentheses",language:"python",algorithm:"valid_parentheses",category:"Stack",
    code:`def is_valid(s):
    stack = []
    pairs = {')': '(', '}': '{', ']': '['}
    for ch in s:
        if ch in '({[': stack.append(ch)
        elif not stack or stack[-1] != pairs[ch]: return False
        else: stack.pop()
    return len(stack) == 0
print(is_valid("({[]})"))`},
  { id:"nge",name:"Next Greater Element",language:"python",algorithm:"next_greater_element",category:"Stack",
    code:`def next_greater_element(arr):
    result = [-1] * len(arr)
    stack = []
    for i in range(len(arr) - 1, -1, -1):
        while stack and stack[-1] <= arr[i]:
            stack.pop()
        result[i] = stack[-1] if stack else -1
        stack.append(arr[i])
    return result
print(next_greater_element([4, 5, 2, 10, 8]))`},
  { id:"daily_temps",name:"Daily Temperatures",language:"python",algorithm:"daily_temperatures",category:"Stack",
    code:`def daily_temperatures(temps):
    result = [0] * len(temps)
    stack = []
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            j = stack.pop()
            result[j] = i - j
        stack.append(i)
    return result
print(daily_temperatures([73,74,75,71,69,72,76,73]))`},
  { id:"postfix",name:"Evaluate Postfix",language:"python",algorithm:"evaluate_postfix",category:"Stack",
    code:`def evaluate_postfix(expr):
    stack = []
    for ch in expr:
        if ch.isdigit(): stack.append(int(ch))
        else:
            b, a = stack.pop(), stack.pop()
            if ch == '+': stack.append(a + b)
            elif ch == '-': stack.append(a - b)
            elif ch == '*': stack.append(a * b)
            elif ch == '/': stack.append(int(a / b))
    return stack[0]
print(evaluate_postfix("231*+9-"))`},
  { id:"histogram",name:"Largest Rectangle",language:"python",algorithm:"largest_rectangle",category:"Stack",
    code:`def largest_rectangle(heights):
    stack = []; max_area = 0
    for i, h in enumerate(heights + [0]):
        while stack and heights[stack[-1]] > h:
            height = heights[stack.pop()]
            width = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, height * width)
        stack.append(i)
    return max_area
print(largest_rectangle([2, 1, 5, 6, 2, 3]))`},
  // Queue
  { id:"circular_queue",name:"Circular Queue",language:"python",algorithm:"circular_queue",category:"Queue",
    code:`class CircularQueue:
    def __init__(self, capacity):
        self.cap = capacity
        self.q = [None] * capacity
        self.front = self.rear = self.size = 0
    def enqueue(self, val):
        if self.size == self.cap: return False
        self.q[self.rear] = val
        self.rear = (self.rear + 1) % self.cap
        self.size += 1; return True
    def dequeue(self):
        if self.size == 0: return None
        val = self.q[self.front]
        self.q[self.front] = None
        self.front = (self.front + 1) % self.cap
        self.size -= 1; return val
cq = CircularQueue(4)
cq.enqueue(1); cq.enqueue(2); cq.enqueue(3)
print(cq.dequeue()); cq.enqueue(4); cq.enqueue(5)`},
  { id:"rotten",name:"Rotten Oranges",language:"python",algorithm:"rotten_oranges",category:"Queue",
    code:`from collections import deque
def rotten_oranges(grid):
    rows, cols = len(grid), len(grid[0])
    queue = deque()
    fresh = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2: queue.append((r, c, 0))
            elif grid[r][c] == 1: fresh += 1
    time = 0
    for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
        pass
    while queue:
        r, c, t = queue.popleft()
        for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
            nr, nc = r+dr, c+dc
            if 0<=nr<rows and 0<=nc<cols and grid[nr][nc]==1:
                grid[nr][nc]=2; fresh-=1; time=max(time,t+1)
                queue.append((nr,nc,t+1))
    return time if fresh==0 else -1
print(rotten_oranges([[2,1,1],[1,1,0],[0,1,1]]))`},
  // Linked List
  { id:"reverse_ll",name:"Reverse Linked List",language:"python",algorithm:"reverse_linked_list",category:"Linked List",
    code:`class ListNode:
    def __init__(self, val): self.val = val; self.next = None

def reverse_linked_list(head):
    prev = None
    curr = head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev

# Build: 1->2->3->4->5
head = ListNode(1)
for v in [2,3,4,5]:
    node = head
    while node.next: node = node.next
    node.next = ListNode(v)
result = []; node = reverse_linked_list(head)
while node: result.append(node.val); node = node.next
print(result)`},
  { id:"detect_cycle",name:"Detect Cycle",language:"python",algorithm:"detect_cycle",category:"Linked List",
    code:`def detect_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False
# Simulated in visualization engine`},
  { id:"lru",name:"LRU Cache",language:"python",algorithm:"lru_cache",category:"Linked List",
    code:`class LRUCache:
    def __init__(self, capacity):
        self.cap = capacity
        self.cache = {}
        self.order = []
    def get(self, key):
        if key not in self.cache: return -1
        self.order.remove(key); self.order.append(key)
        return self.cache[key]
    def put(self, key, value):
        if key in self.cache: self.order.remove(key)
        elif len(self.cache) >= self.cap:
            lru = self.order.pop(0); del self.cache[lru]
        self.cache[key] = value; self.order.append(key)
lru = LRUCache(3)
lru.put(1,1); lru.put(2,2); lru.put(3,3)
print(lru.get(1)); lru.put(4,4)
print(lru.get(2)); print(lru.get(3))`},
  // Tree
  { id:"tree_dfs",name:"Tree DFS",language:"python",algorithm:"tree_dfs",category:"Tree",
    code:`class TreeNode:
    def __init__(self, val): self.val=val; self.left=self.right=None

def inorder(root):
    if not root: return []
    return inorder(root.left) + [root.val] + inorder(root.right)

def preorder(root):
    if not root: return []
    return [root.val] + preorder(root.left) + preorder(root.right)

root = TreeNode(4)
root.left = TreeNode(2); root.right = TreeNode(6)
root.left.left = TreeNode(1); root.left.right = TreeNode(3)
root.right.left = TreeNode(5); root.right.right = TreeNode(7)
print("Inorder:", inorder(root))
print("Preorder:", preorder(root))`},
  { id:"tree_bfs",name:"Tree BFS",language:"python",algorithm:"tree_bfs",category:"Tree",
    code:`from collections import deque
def level_order(root):
    if not root: return []
    result = []; queue = deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
        result.append(level)
    return result
# Uses tree from DFS example`},
  { id:"lca",name:"LCA",language:"python",algorithm:"lca",category:"Tree",
    code:`def lowest_common_ancestor(root, p, q):
    if not root or root == p or root == q:
        return root
    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)
    if left and right: return root
    return left if left else right`},
  { id:"validate_bst",name:"Validate BST",language:"python",algorithm:"validate_bst",category:"Tree",
    code:`def is_valid_bst(root, min_val=float('-inf'), max_val=float('inf')):
    if not root: return True
    if not (min_val < root.val < max_val): return False
    return (is_valid_bst(root.left, min_val, root.val) and
            is_valid_bst(root.right, root.val, max_val))
# Tree visualization in engine`},
  // Heap
  { id:"heapify",name:"Heapify",language:"python",algorithm:"heapify",category:"Heap",
    code:`def heapify(arr, n, i):
    largest = i; l = 2*i+1; r = 2*i+2
    if l < n and arr[l] > arr[largest]: largest = l
    if r < n and arr[r] > arr[largest]: largest = r
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)

arr = [3, 9, 2, 1, 4, 5]
for i in range(len(arr)//2-1, -1, -1):
    heapify(arr, len(arr), i)
print("Max-heap:", arr)`},
  { id:"kth_largest",name:"Kth Largest",language:"python",algorithm:"kth_largest",category:"Heap",
    code:`import heapq
def kth_largest(nums, k):
    heap = []
    for num in nums:
        heapq.heappush(heap, num)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]
print(kth_largest([3, 2, 1, 5, 6, 4], 2))`},
  { id:"top_k",name:"Top K Frequent",language:"python",algorithm:"top_k_frequent",category:"Heap",
    code:`import heapq
from collections import Counter
def top_k_frequent(nums, k):
    count = Counter(nums)
    heap = []
    for num, freq in count.items():
        heapq.heappush(heap, (freq, num))
        if len(heap) > k: heapq.heappop(heap)
    return [x[1] for x in heap]
print(top_k_frequent([1,1,1,2,2,3], 2))`},
  { id:"median",name:"Median Finder",language:"python",algorithm:"median_finder",category:"Heap",
    code:`import heapq
class MedianFinder:
    def __init__(self): self.lo=[]; self.hi=[]
    def add(self, num):
        heapq.heappush(self.lo, -num)
        heapq.heappush(self.hi, -heapq.heappop(self.lo))
        if len(self.hi) > len(self.lo):
            heapq.heappush(self.lo, -heapq.heappop(self.hi))
    def find_median(self):
        return -self.lo[0] if len(self.lo)>len(self.hi) else (-self.lo[0]+self.hi[0])/2
mf = MedianFinder()
for n in [5,15,1,3]: mf.add(n); print(mf.find_median())`},
  // Hashing
  { id:"two_sum",name:"Two Sum",language:"python",algorithm:"two_sum",category:"Hashing",
    code:`def two_sum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []
print(two_sum([2, 7, 11, 15], 9))`},
  { id:"anagrams",name:"Group Anagrams",language:"python",algorithm:"group_anagrams",category:"Hashing",
    code:`from collections import defaultdict
def group_anagrams(words):
    groups = defaultdict(list)
    for word in words:
        key = ''.join(sorted(word))
        groups[key].append(word)
    return list(groups.values())
print(group_anagrams(["eat","tea","tan","ate","nat","bat"]))`},
  { id:"consecutive",name:"Longest Consecutive",language:"python",algorithm:"longest_consecutive",category:"Hashing",
    code:`def longest_consecutive(nums):
    num_set = set(nums)
    best = 0
    for num in num_set:
        if num - 1 not in num_set:
            curr = num; length = 0
            while curr in num_set: curr += 1; length += 1
            best = max(best, length)
    return best
print(longest_consecutive([100, 4, 200, 1, 3, 2]))`},
  { id:"subarray_sum",name:"Subarray Sum = K",language:"python",algorithm:"subarray_sum_k",category:"Hashing",
    code:`def subarray_sum(nums, k):
    prefix_map = {0: 1}
    prefix_sum = count = 0
    for num in nums:
        prefix_sum += num
        count += prefix_map.get(prefix_sum - k, 0)
        prefix_map[prefix_sum] = prefix_map.get(prefix_sum, 0) + 1
    return count
print(subarray_sum([1, 1, 1, 2, 3], 2))`},
  // Greedy
  { id:"activity",name:"Activity Selection",language:"python",algorithm:"activity_selection",category:"Greedy",
    code:`def activity_selection(activities):
    activities.sort(key=lambda x: x[1])
    selected = []; last_end = -1
    for start, end in activities:
        if start >= last_end:
            selected.append((start, end)); last_end = end
    return selected
acts = [(1,4),(3,5),(0,6),(5,7),(3,8),(5,9),(6,10)]
print(activity_selection(acts))`},
  { id:"frac_knapsack",name:"Fractional Knapsack",language:"python",algorithm:"fractional_knapsack",category:"Greedy",
    code:`def fractional_knapsack(items, capacity):
    items.sort(key=lambda x: x[0]/x[1], reverse=True)
    total = 0; remaining = capacity
    for val, wt in items:
        if wt <= remaining: total += val; remaining -= wt
        else: total += val * (remaining / wt); break
    return total
print(fractional_knapsack([(60,10),(100,20),(120,30)], 50))`},
  { id:"jump",name:"Jump Game",language:"python",algorithm:"jump_game",category:"Greedy",
    code:`def can_jump(nums):
    max_reach = 0
    for i, jump in enumerate(nums):
        if i > max_reach: return False
        max_reach = max(max_reach, i + jump)
    return True
print(can_jump([2, 3, 1, 1, 4]))`},
  { id:"gas",name:"Gas Station",language:"python",algorithm:"gas_station",category:"Greedy",
    code:`def gas_station(gas, cost):
    total = curr = start = 0
    for i in range(len(gas)):
        diff = gas[i] - cost[i]; total += diff; curr += diff
        if curr < 0: start = i + 1; curr = 0
    return start if total >= 0 else -1
print(gas_station([1,2,3,4,5], [3,4,5,1,2]))`},
  { id:"candy",name:"Candy Distribution",language:"python",algorithm:"candy_distribution",category:"Greedy",
    code:`def candy(ratings):
    n = len(ratings); candies = [1] * n
    for i in range(1, n):
        if ratings[i] > ratings[i-1]: candies[i] = candies[i-1] + 1
    for i in range(n-2, -1, -1):
        if ratings[i] > ratings[i+1] and candies[i] <= candies[i+1]:
            candies[i] = candies[i+1] + 1
    return sum(candies)
print(candy([1, 0, 2]))`},
  { id:"huffman",name:"Huffman Coding",language:"python",algorithm:"huffman_coding",category:"Greedy",
    code:`import heapq
def huffman(freq):
    heap = [(v, k) for k, v in freq.items()]
    heapq.heapify(heap)
    while len(heap) > 1:
        f1, n1 = heapq.heappop(heap)
        f2, n2 = heapq.heappop(heap)
        heapq.heappush(heap, (f1+f2, f"({n1}+{n2})"))
    return heap[0]
freq = {'a':5,'b':9,'c':12,'d':13,'e':16,'f':45}
print(huffman(freq))`},
  // DP
  { id:"stairs",name:"Climbing Stairs",language:"python",algorithm:"climbing_stairs",category:"DP",
    code:`def climbing_stairs(n):
    dp = [0] * (n + 1)
    dp[0] = dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i-1] + dp[i-2]
    return dp[n]
print(climbing_stairs(6))`},
  { id:"robber",name:"House Robber",language:"python",algorithm:"house_robber",category:"DP",
    code:`def rob(nums):
    if not nums: return 0
    if len(nums) == 1: return nums[0]
    dp = [0] * len(nums)
    dp[0] = nums[0]; dp[1] = max(nums[0], nums[1])
    for i in range(2, len(nums)):
        dp[i] = max(dp[i-1], dp[i-2] + nums[i])
    return dp[-1]
print(rob([2, 7, 9, 3, 1]))`},
  { id:"coins",name:"Coin Change",language:"python",algorithm:"coin_change",category:"DP",
    code:`def coin_change(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i:
                dp[i] = min(dp[i], dp[i - coin] + 1)
    return dp[amount] if dp[amount] != float('inf') else -1
print(coin_change([1, 5, 11], 15))`},
  { id:"knapsack",name:"Knapsack",language:"python",algorithm:"knapsack",category:"DP",
    code:`def knapsack(weights, values, capacity):
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for w in range(capacity + 1):
            dp[i][w] = dp[i-1][w]
            if weights[i-1] <= w:
                dp[i][w] = max(dp[i][w], dp[i-1][w-weights[i-1]] + values[i-1])
    return dp[n][capacity]
print(knapsack([2,3,4,5], [3,4,5,6], 8))`},
  { id:"lcs",name:"LCS",language:"python",algorithm:"lcs",category:"DP",
    code:`def lcs(s1, s2):
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i-1] == s2[j-1]: dp[i][j] = dp[i-1][j-1] + 1
            else: dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp[m][n]
print(lcs("ABCBDAB", "BDCAB"))`},
  { id:"lis",name:"LIS",language:"python",algorithm:"lis",category:"DP",
    code:`def lis(nums):
    dp = [1] * len(nums)
    for i in range(1, len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)
print(lis([10, 9, 2, 5, 3, 7, 101, 18]))`},
  { id:"edit_dist",name:"Edit Distance",language:"python",algorithm:"edit_distance",category:"DP",
    code:`def edit_distance(word1, word2):
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1): dp[i][0] = i
    for j in range(n + 1): dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i-1] == word2[j-1]: dp[i][j] = dp[i-1][j-1]
            else: dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
    return dp[m][n]
print(edit_distance("horse", "ros"))`},
  { id:"partition",name:"Partition Equal Subset",language:"python",algorithm:"partition_equal_subset",category:"DP",
    code:`def can_partition(nums):
    total = sum(nums)
    if total % 2 != 0: return False
    target = total // 2
    dp = [False] * (target + 1)
    dp[0] = True
    for num in nums:
        for j in range(target, num - 1, -1):
            dp[j] = dp[j] or dp[j - num]
    return dp[target]
print(can_partition([1, 5, 11, 5]))`},
  { id:"palindrome_dp",name:"Palindromic Substrings",language:"python",algorithm:"palindromic_substrings",category:"DP",
    code:`def count_substrings(s):
    count = 0
    for center in range(2 * len(s) - 1):
        lo, hi = center // 2, center // 2 + center % 2
        while lo >= 0 and hi < len(s) and s[lo] == s[hi]:
            count += 1; lo -= 1; hi += 1
    return count
print(count_substrings("aaa"))`},
  // Graph
  { id:"bfs_graph",name:"BFS",language:"python",algorithm:"bfs",category:"Graph",
    code:`from collections import deque
def bfs(graph, start):
    visited = set([start])
    queue = deque([start])
    order = []
    while queue:
        node = queue.popleft(); order.append(node)
        for nb in graph[node]:
            if nb not in visited:
                visited.add(nb); queue.append(nb)
    return order
graph = {0:[1,2],1:[0,3,4],2:[0,5],3:[1],4:[1,5],5:[2,4]}
print(bfs(graph, 0))`},
  { id:"dfs_graph",name:"DFS",language:"python",algorithm:"dfs",category:"Graph",
    code:`def dfs(graph, node, visited=None, order=None):
    if visited is None: visited = set(); order = []
    visited.add(node); order.append(node)
    for nb in graph[node]:
        if nb not in visited: dfs(graph, nb, visited, order)
    return order
graph = {0:[1,2],1:[0,3,4],2:[0,5],3:[1],4:[1,5],5:[2,4]}
print(dfs(graph, 0))`},
  { id:"dijkstra",name:"Dijkstra",language:"python",algorithm:"dijkstra",category:"Graph",
    code:`import heapq
def dijkstra(graph, start):
    dist = {n: float('inf') for n in graph}
    dist[start] = 0; heap = [(0, start)]
    while heap:
        cost, node = heapq.heappop(heap)
        if cost > dist[node]: continue
        for nb, w in graph[node]:
            if cost + w < dist[nb]:
                dist[nb] = cost + w; heapq.heappush(heap, (dist[nb], nb))
    return dist
graph = {'A':[('B',1),('C',4)],'B':[('A',1),('C',2),('D',5)],'C':[('A',4),('B',2),('D',1)],'D':[('B',5),('C',1)]}
print(dijkstra(graph, 'A'))`},
  { id:"bellman",name:"Bellman-Ford",language:"python",algorithm:"bellman_ford",category:"Graph",
    code:`def bellman_ford(vertices, edges, start):
    dist = {v: float('inf') for v in vertices}
    dist[start] = 0
    for _ in range(len(vertices) - 1):
        for u, v, w in edges:
            if dist[u] + w < dist[v]: dist[v] = dist[u] + w
    return dist
verts = ['A','B','C','D']
edges = [('A','B',1),('A','C',4),('B','C',2),('B','D',5),('C','D',1)]
print(bellman_ford(verts, edges, 'A'))`},
  { id:"floyd",name:"Floyd-Warshall",language:"python",algorithm:"floyd_warshall",category:"Graph",
    code:`def floyd_warshall(graph):
    n = len(graph)
    dist = [row[:] for row in graph]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist
INF = float('inf')
graph = [[0,3,INF,7],[8,0,2,INF],[5,INF,0,1],[2,INF,INF,0]]
print(floyd_warshall(graph))`},
  { id:"topo",name:"Topological Sort",language:"python",algorithm:"topological_sort",category:"Graph",
    code:`def topological_sort(graph):
    visited = set(); order = []
    def dfs(node):
        visited.add(node)
        for nb in graph.get(node, []):
            if nb not in visited: dfs(nb)
        order.append(node)
    for node in graph:
        if node not in visited: dfs(node)
    return list(reversed(order))
graph = {0:[1,2],1:[3],2:[3],3:[4],4:[]}
print(topological_sort(graph))`},
  { id:"union_find",name:"Union Find",language:"python",algorithm:"union_find",category:"Graph",
    code:`class UnionFind:
    def __init__(self, n): self.parent=list(range(n)); self.rank=[0]*n
    def find(self, x):
        if self.parent[x]!=x: self.parent[x]=self.find(self.parent[x])
        return self.parent[x]
    def union(self, a, b):
        ra,rb=self.find(a),self.find(b)
        if ra==rb: return False
        if self.rank[ra]<self.rank[rb]: ra,rb=rb,ra
        self.parent[rb]=ra
        if self.rank[ra]==self.rank[rb]: self.rank[ra]+=1
        return True
uf = UnionFind(6)
for a,b in [(0,1),(1,2),(3,4),(2,4)]: uf.union(a,b)
print([uf.find(i) for i in range(6)])`},
  { id:"bipartite",name:"Bipartite Check",language:"python",algorithm:"bipartite_check",category:"Graph",
    code:`from collections import deque
def is_bipartite(graph):
    color = {}
    for start in graph:
        if start in color: continue
        queue = deque([start]); color[start] = 0
        while queue:
            node = queue.popleft()
            for nb in graph[node]:
                if nb not in color: color[nb]=1-color[node]; queue.append(nb)
                elif color[nb]==color[node]: return False
    return True
graph = {0:[1,3],1:[0,2],2:[1,3],3:[0,2]}
print(is_bipartite(graph))`},
  { id:"prims",name:"Prim's MST",language:"python",algorithm:"prims",category:"Graph",
    code:`import heapq
def prims(graph, start):
    visited = {start}; edges = [(w,start,v) for v,w in graph[start]]
    heapq.heapify(edges); mst = []; total = 0
    while edges:
        w,u,v = heapq.heappop(edges)
        if v in visited: continue
        visited.add(v); mst.append((u,v,w)); total += w
        for nb,wt in graph[v]:
            if nb not in visited: heapq.heappush(edges,(wt,v,nb))
    return mst, total
graph = {'A':[('B',2),('C',3)],'B':[('A',2),('C',1),('D',4)],'C':[('A',3),('B',1),('D',5)],'D':[('B',4),('C',5)]}
mst, cost = prims(graph,'A')
print(f"MST: {mst}, Cost: {cost}")`},
  { id:"kruskals",name:"Kruskal's MST",language:"python",algorithm:"kruskals",category:"Graph",
    code:`def kruskals(vertices, edges):
    parent={v:v for v in vertices}; rank={v:0 for v in vertices}
    def find(x): parent[x]=find(parent[x]) if parent[x]!=x else x; return parent[x]
    def union(a,b):
        ra,rb=find(a),find(b)
        if ra==rb: return False
        if rank[ra]<rank[rb]: ra,rb=rb,ra
        parent[rb]=ra
        if rank[ra]==rank[rb]: rank[ra]+=1
        return True
    mst=[]; total=0
    for w,u,v in sorted(edges):
        if union(u,v): mst.append((u,v,w)); total+=w
    return mst, total
verts=['A','B','C','D']
edges=[(1,'A','B'),(2,'A','C'),(3,'B','C'),(4,'B','D'),(5,'C','D')]
print(kruskals(verts,edges))`},
  // Trie
  { id:"trie",name:"Trie",language:"python",algorithm:"trie",category:"Trie",
    code:`class Trie:
    def __init__(self): self.root = {}
    def insert(self, word):
        node = self.root
        for ch in word: node = node.setdefault(ch, {})
        node['#'] = True
    def search(self, word):
        node = self.root
        for ch in word:
            if ch not in node: return False
            node = node[ch]
        return '#' in node
t = Trie()
for w in ["apple","app","application"]: t.insert(w)
print(t.search("app")); print(t.search("apt"))`},
  // String
  { id:"kmp",name:"KMP Search",language:"python",algorithm:"kmp",category:"String",
    code:`def kmp_search(text, pattern):
    m = len(pattern); lps = [0] * m; k = 0
    for i in range(1, m):
        while k > 0 and pattern[k] != pattern[i]: k = lps[k-1]
        if pattern[k] == pattern[i]: k += 1
        lps[i] = k
    j = 0; matches = []
    for i in range(len(text)):
        while j > 0 and text[i] != pattern[j]: j = lps[j-1]
        if text[i] == pattern[j]: j += 1
        if j == m: matches.append(i-m+1); j = lps[j-1]
    return matches
print(kmp_search("AABABCABAB", "ABAB"))`},
  { id:"rabin",name:"Rabin-Karp",language:"python",algorithm:"rabin_karp",category:"String",
    code:`def rabin_karp(text, pattern, d=256, q=101):
    m, n = len(pattern), len(text); matches = []
    h = pow(d, m-1, q)
    ph = sum(ord(pattern[i]) * pow(d, m-1-i, q) % q for i in range(m)) % q
    th = sum(ord(text[i]) * pow(d, m-1-i, q) % q for i in range(m)) % q
    for i in range(n - m + 1):
        if ph == th and text[i:i+m] == pattern: matches.append(i)
        if i < n - m:
            th = (d * (th - ord(text[i]) * h) + ord(text[i+m])) % q
            if th < 0: th += q
    return matches
print(rabin_karp("ABCABD", "ABD"))`},
  { id:"z_algo",name:"Z-Algorithm",language:"python",algorithm:"z_algorithm",category:"String",
    code:`def z_function(s):
    n = len(s); Z = [0] * n; Z[0] = n; l = r = 0
    for i in range(1, n):
        if i < r: Z[i] = min(r - i, Z[i - l])
        while i + Z[i] < n and s[Z[i]] == s[i + Z[i]]: Z[i] += 1
        if i + Z[i] > r: l, r = i, i + Z[i]
    return Z
print(z_function("aabxaab"))`},
  { id:"manacher",name:"Manacher's",language:"python",algorithm:"manacher",category:"String",
    code:`def manacher(s):
    n = len(s); p = [0] * n; c = r = 0
    for i in range(n):
        mirror = 2 * c - i
        if i < r: p[i] = min(r - i, p[mirror])
        while i+p[i]+1 < n and i-p[i]-1 >= 0 and s[i+p[i]+1] == s[i-p[i]-1]:
            p[i] += 1
        if i + p[i] > r: c, r = i, i + p[i]
    mc = p.index(max(p))
    return s[mc - max(p):mc + max(p) + 1]
print(manacher("racecar"))`},
  // Bit Manipulation
  { id:"set_bits",name:"Count Set Bits",language:"python",algorithm:"count_set_bits",category:"Bit",
    code:`def count_set_bits(n):
    count = 0
    while n:
        n &= (n - 1)
        count += 1
    return count
for n in [7, 12, 255]:
    print(f"popcount({n}) = {count_set_bits(n)}")`},
  { id:"pow2",name:"Power of Two",language:"python",algorithm:"power_of_two",category:"Bit",
    code:`def is_power_of_two(n):
    return n > 0 and (n & (n - 1)) == 0
for n in [1, 2, 3, 4, 16, 18]:
    print(f"{n} -> {is_power_of_two(n)}")`},
  { id:"single_num",name:"Single Number",language:"python",algorithm:"single_number",category:"Bit",
    code:`def single_number(nums):
    xor = 0
    for num in nums: xor ^= num
    return xor
print(single_number([4, 1, 2, 1, 2]))`},
  // Advanced
  { id:"gradient",name:"Gradient Descent",language:"python",algorithm:"gradient_descent",category:"Advanced",
    code:`def gradient_descent(learning_rate=0.1, iterations=10):
    x = 10.0  # minimize f(x) = x^2
    for i in range(iterations):
        gradient = 2 * x
        x = x - learning_rate * gradient
        print(f"iter {i+1}: x={x:.4f}, loss={x**2:.6f}")
    return x
gradient_descent()`},
  { id:"minimax",name:"Minimax",language:"python",algorithm:"minimax",category:"Advanced",
    code:`def minimax(node, is_maximizer, tree, values):
    if node in values: return values[node]
    children = tree[node]
    if is_maximizer:
        return max(minimax(c, False, tree, values) for c in children)
    else:
        return min(minimax(c, True, tree, values) for c in children)
tree = {0:[1,2],1:[3,4],2:[5,6],3:[],4:[],5:[],6:[]}
values = {3:3,4:5,5:2,6:9}
print(minimax(0, True, tree, values))`},
  { id:"convex",name:"Convex Hull",language:"python",algorithm:"convex_hull",category:"Advanced",
    code:`import math
def convex_hull(points):
    pivot = min(points, key=lambda p: (p[1], p[0]))
    def cross(o, a, b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    pts = [pivot] + sorted([p for p in points if p!=pivot],
           key=lambda p: math.atan2(p[1]-pivot[1], p[0]-pivot[0]))
    hull = []
    for p in pts:
        while len(hull)>=2 and cross(hull[-2],hull[-1],p)<=0: hull.pop()
        hull.append(p)
    return hull
pts = [(0,3),(1,1),(2,2),(4,4),(0,0),(1,2),(3,1),(3,3)]
print(convex_hull(pts))`},
  // Loop fallback
  { id:"loop",name:"For Loop",language:"python",algorithm:"loop",category:"Basic",
    code:`for i in range(0, 8):
    print(i)`},
];

export const CATEGORIES = [...new Set(EXAMPLES.map(e => e.category))];
