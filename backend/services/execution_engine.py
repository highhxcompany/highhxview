"""
CodeVis AI — Comprehensive Rule-Based Execution Engine
100+ algorithms. No AI APIs. Pure simulation.
"""
import re
import heapq
from collections import deque, defaultdict, Counter


def generate_execution_steps(code: str, language: str = "python", algo_hint: str = None) -> dict:
    c = code.lower()
    algo = algo_hint or _detect(c)
    fn = REGISTRY.get(algo, _loop_steps)
    steps = fn(code)
    return {"algorithm": algo.replace("_", " ").title(), "steps": steps}


def _detect(c):
    if "bubble" in c or re.search(r"arr\[j\].*arr\[j\s*\+\s*1\]", c): return "bubble_sort"
    if "heap_sort" in c or ("heapify" in c and "for i in range" in c): return "heap_sort"
    if "counting_sort" in c or "count_sort" in c: return "counting_sort"
    if "radix" in c: return "radix_sort"
    if "bucket" in c: return "bucket_sort"
    if "merge_sort" in c or ("merge" in c and "mid" in c and "sort" in c): return "merge_sort"
    if "quick_sort" in c or ("pivot" in c and "partition" in c): return "quick_sort"
    if "selection_sort" in c or ("min_idx" in c): return "selection_sort"
    if "insertion_sort" in c or ("key" in c and "j >= 0" in c): return "insertion_sort"
    if "binary_search" in c or ("mid" in c and "left" in c and "right" in c and "target" in c): return "binary_search"
    if "linear_search" in c: return "linear_search"
    if "hanoi" in c or "tower" in c: return "tower_of_hanoi"
    if "fibonacci" in c or re.search(r"fib\w*\(n\s*-\s*1\)", c): return "fibonacci"
    if "factorial" in c: return "factorial"
    if "n_queens" in c or "queens" in c: return "n_queens"
    if "permutation" in c: return "permutations"
    if "subset" in c: return "subsets"
    if "combination_sum" in c: return "combination_sum"
    if "trapping" in c or ("trap" in c and "rain" in c): return "trapping_rain_water"
    if "container" in c and "water" in c: return "container_with_water"
    if "three_sum" in c or "3sum" in c: return "three_sum"
    if "move_zeroes" in c: return "move_zeroes"
    if "two_sum" in c and "sorted" in c: return "two_sum_ii"
    if "max_sum_subarray" in c or ("sliding" in c and "window" in c): return "max_sum_subarray"
    if "longest_substring" in c or ("longest" in c and "repeating" in c): return "longest_substring"
    if "minimum_window" in c or "min_window" in c: return "minimum_window"
    if "valid_parentheses" in c or ("parenthes" in c and "stack" in c): return "valid_parentheses"
    if "next_greater" in c: return "next_greater_element"
    if "daily_temperatures" in c: return "daily_temperatures"
    if "postfix" in c: return "evaluate_postfix"
    if "histogram" in c or "largest_rectangle" in c: return "largest_rectangle"
    if "circular_queue" in c: return "circular_queue"
    if "rotten" in c: return "rotten_oranges"
    if "reverse_linked" in c or ("reverse" in c and "linked" in c): return "reverse_linked_list"
    if "detect_cycle" in c or ("slow" in c and "fast" in c): return "detect_cycle"
    if "merge_two_sorted" in c or ("merge" in c and "linked" in c): return "merge_sorted_lists"
    if "lru" in c: return "lru_cache"
    if "listnode" in c: return "reverse_linked_list"
    if "inorder" in c or "preorder" in c or "postorder" in c: return "tree_dfs"
    if "level_order" in c or ("bfs" in c and "tree" in c): return "tree_bfs"
    if "lca" in c or "lowest_common" in c: return "lca"
    if "validate_bst" in c: return "validate_bst"
    if "height" in c and "tree" in c: return "tree_height"
    if "treenode" in c: return "tree_dfs"
    if "kth_largest" in c: return "kth_largest"
    if "top_k_frequent" in c: return "top_k_frequent"
    if "median_finder" in c: return "median_finder"
    if "heapify" in c: return "heapify"
    if "two_sum" in c: return "two_sum"
    if "group_anagram" in c: return "group_anagrams"
    if "longest_consecutive" in c: return "longest_consecutive"
    if "subarray_sum" in c: return "subarray_sum_k"
    if "activity_selection" in c: return "activity_selection"
    if "fractional_knapsack" in c: return "fractional_knapsack"
    if "jump_game" in c: return "jump_game"
    if "gas_station" in c: return "gas_station"
    if "candy" in c: return "candy_distribution"
    if "climbing_stairs" in c: return "climbing_stairs"
    if "house_robber" in c: return "house_robber"
    if "coin_change" in c: return "coin_change"
    if "knapsack" in c: return "knapsack"
    if "longest_common" in c or "lcs" in c: return "lcs"
    if "longest_increasing" in c or "lis" in c: return "lis"
    if "edit_distance" in c: return "edit_distance"
    if "partition_equal" in c: return "partition_equal_subset"
    if "palindromic_substrings" in c: return "palindromic_substrings"
    if "dijkstra" in c: return "dijkstra"
    if "bellman_ford" in c: return "bellman_ford"
    if "floyd_warshall" in c: return "floyd_warshall"
    if "prim" in c: return "prims"
    if "kruskal" in c: return "kruskals"
    if "topological" in c: return "topological_sort"
    if "union_find" in c or "dsu" in c: return "union_find"
    if "bipartite" in c: return "bipartite_check"
    if "trie" in c: return "trie"
    if "kmp" in c or "knuth" in c: return "kmp"
    if "rabin_karp" in c or "rolling_hash" in c: return "rabin_karp"
    if "z_algorithm" in c or "z_function" in c: return "z_algorithm"
    if "manacher" in c: return "manacher"
    if "count_set_bits" in c or "popcount" in c: return "count_set_bits"
    if "power_of_two" in c: return "power_of_two"
    if "single_number" in c: return "single_number"
    if "gradient_descent" in c: return "gradient_descent"
    if "minimax" in c: return "minimax"
    if "convex_hull" in c: return "convex_hull"
    if "huffman" in c: return "huffman_coding"
    if "bfs" in c or ("queue" in c and "visited" in c): return "bfs"
    if "dfs" in c or ("visited" in c and "graph" in c): return "dfs"
    if "stack" in c and ("push" in c or "pop" in c): return "stack_ops"
    if "for" in c or "while" in c: return "loop"
    return "loop"


def _s(step, line, lc, desc, variables, array=None, active=None, comparing=None,
       sorted_idx=None, swap=False, output=None, explanation=None, stack_state=None):
    return {
        "step": step, "line": line, "line_code": lc, "description": desc,
        "explanation": explanation or desc,
        "variables": {k: v for k, v in variables.items() if v is not None},
        "array_state": array or [], "active_indices": active or [],
        "comparing_indices": comparing or [], "sorted_indices": sorted_idx or [],
        "swap": swap, "output": output, "stack_state": stack_state,
    }

def _step(steps, line, lc, desc, variables, **kw):
    steps.append(_s(len(steps)+1, line, lc, desc, variables, **kw))

# ── SORTING ──────────────────────────────────────────────────────────────────

def _bubble_sort_steps(code):
    arr=[64,34,25,12,22,11,90]; steps=[]; n=len(arr); swaps=0; comps=0
    _step(steps,1,f"arr={arr}","Initialize array",{"n":n,"swaps":0},array=arr[:],
          explanation="Bubble Sort repeatedly compares adjacent pairs and swaps if out of order. O(n²).")
    for i in range(n-1):
        for j in range(n-i-1):
            comps+=1
            _step(steps,4,f"arr[{j}]({arr[j]}) > arr[{j+1}]({arr[j+1]})?",
                  f"Compare arr[{j}]={arr[j]} with arr[{j+1}]={arr[j+1]}",
                  {"i":i,"j":j,"swaps":swaps,"comparisons":comps},
                  array=arr[:],active=[j],comparing=[j+1],sorted_idx=list(range(n-i,n)),
                  explanation=f"{'Will swap' if arr[j]>arr[j+1] else 'No swap'} — {'left>right' if arr[j]>arr[j+1] else 'in order'}.")
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]; swaps+=1
                _step(steps,5,f"swap arr[{j}]↔arr[{j+1}]",f"Swapped! Array:{arr}",
                      {"i":i,"j":j,"swaps":swaps},array=arr[:],active=[j],comparing=[j+1],
                      sorted_idx=list(range(n-i,n)),swap=True,
                      explanation=f"Swapped. Total swaps:{swaps}.")
    _step(steps,6,"return arr",f"Sorted:{arr}",{"swaps":swaps,"comparisons":comps},
          array=arr[:],sorted_idx=list(range(n)),output=str(arr),
          explanation=f"Done! {swaps} swaps, {comps} comparisons.")
    return steps

def _selection_sort_steps(code):
    arr=[29,10,14,37,13,5,21]; steps=[]; n=len(arr)
    _step(steps,1,f"arr={arr}","Initialize array",{"n":n},array=arr[:],
          explanation="Selection Sort finds minimum in unsorted portion, places at front. O(n²).")
    for i in range(n):
        min_idx=i
        _step(steps,3,f"min_idx={i}",f"Pass {i+1}: assume min at index {i}",{"i":i,"min_idx":min_idx},
              array=arr[:],active=[i],sorted_idx=list(range(i)),
              explanation=f"Start pass {i+1}. Assume index {i} (val={arr[i]}) is minimum.")
        for j in range(i+1,n):
            _step(steps,5,f"arr[{j}]={arr[j]}<arr[{min_idx}]={arr[min_idx]}?",f"Check index {j}",
                  {"i":i,"j":j,"min_idx":min_idx},array=arr[:],active=[min_idx],comparing=[j],
                  sorted_idx=list(range(i)),
                  explanation=f"{'New min!' if arr[j]<arr[min_idx] else 'Not smaller.'}")
            if arr[j]<arr[min_idx]: min_idx=j
        if min_idx!=i:
            arr[i],arr[min_idx]=arr[min_idx],arr[i]
            _step(steps,7,f"swap arr[{i}]↔arr[{min_idx}]",f"Place min at pos {i}. Array:{arr}",
                  {"i":i,"min_idx":min_idx},array=arr[:],active=[i],
                  sorted_idx=list(range(i+1)),swap=True,explanation=f"Array:{arr}")
    _step(steps,8,"return arr",f"Sorted:{arr}",{"result":str(arr)},
          array=arr[:],sorted_idx=list(range(n)),output=str(arr),explanation="Selection Sort complete.")
    return steps

def _insertion_sort_steps(code):
    arr=[12,11,13,5,6,3]; steps=[]; n=len(arr)
    _step(steps,1,f"arr={arr}","Initialize array",{"n":n},array=arr[:],sorted_idx=[0],
          explanation="Insertion Sort builds sorted portion one element at a time. O(n²) worst, O(n) best.")
    for i in range(1,n):
        key=arr[i]; j=i-1
        _step(steps,3,f"key=arr[{i}]={key}",f"Pick key={key}",{"i":i,"key":key,"j":j},
              array=arr[:],active=[i],sorted_idx=list(range(i)),
              explanation=f"Pick element {key}. Insert into sorted portion 0..{i-1}.")
        while j>=0 and arr[j]>key:
            arr[j+1]=arr[j]
            _step(steps,5,f"arr[{j+1}]=arr[{j}]={arr[j]}",f"Shift {arr[j]} right",
                  {"i":i,"key":key,"j":j},array=arr[:],active=[j+1],comparing=[j],
                  sorted_idx=list(range(i)),explanation=f"arr[{j}]={arr[j]}>key={key}, shift right.")
            j-=1
        arr[j+1]=key
        _step(steps,6,f"arr[{j+1}]={key}",f"Insert {key} at {j+1}",{"i":i,"key":key,"pos":j+1},
              array=arr[:],active=[j+1],sorted_idx=list(range(i+1)),
              explanation=f"Inserted {key} at index {j+1}. Sorted: {arr[:i+1]}")
    _step(steps,7,"return arr",f"Sorted:{arr}",{"result":str(arr)},
          array=arr[:],sorted_idx=list(range(n)),output=str(arr),explanation="Insertion Sort complete.")
    return steps

def _merge_sort_steps(code):
    arr=[38,27,43,3,9,82,10]; steps=[]
    _step(steps,1,f"arr={arr}","Initialize for Merge Sort",{"n":len(arr)},array=arr[:],
          explanation="Merge Sort divides array in half recursively then merges. O(n log n) guaranteed.")
    def merge_sort(a,depth=0):
        if len(a)<=1: return a
        mid=len(a)//2; left=a[:mid]; right=a[mid:]
        _step(steps,2,f"split({a})→{left}|{right}",f"Split into {left} and {right}",
              {"depth":depth,"left":str(left),"right":str(right)},array=a[:],
              explanation=f"Divide at mid={mid}. Left={left}, Right={right}.")
        left=merge_sort(left,depth+1); right=merge_sort(right,depth+1)
        merged=[]; i=j=0
        while i<len(left) and j<len(right):
            _step(steps,5,f"compare {left[i]} vs {right[j]}",
                  f"Pick {'left' if left[i]<=right[j] else 'right'} ({min(left[i],right[j])})",
                  {"depth":depth,"merged":str(merged)},array=(merged+left[i:]+right[j:])[:],
                  explanation=f"{'left[i]' if left[i]<=right[j] else 'right[j]'} is smaller.")
            if left[i]<=right[j]: merged.append(left[i]); i+=1
            else: merged.append(right[j]); j+=1
        merged.extend(left[i:]); merged.extend(right[j:])
        _step(steps,7,f"merged={merged}",f"Merged:{merged}",{"depth":depth,"result":str(merged)},
              array=merged[:],sorted_idx=list(range(len(merged))),explanation=f"Merge complete: {merged}")
        return merged
    result=merge_sort(arr)
    _step(steps,8,f"return {result}",f"Final sorted:{result}",{"result":str(result)},
          array=result[:],sorted_idx=list(range(len(result))),output=str(result),
          explanation="Merge Sort complete. O(n log n) time, O(n) space.")
    return steps

def _quick_sort_steps(code):
    arr=[10,7,8,9,1,5]; steps=[]
    _step(steps,1,f"arr={arr}","Initialize for Quick Sort",{"n":len(arr)},array=arr[:],
          explanation="Quick Sort picks pivot, partitions, recurses. O(n log n) avg, O(n²) worst.")
    def qs(a,lo,hi,depth=0):
        if lo>=hi: return
        pivot=a[hi]
        _step(steps,3,f"pivot=arr[{hi}]={pivot}",f"Pivot={pivot} at index {hi}",
              {"lo":lo,"hi":hi,"pivot":pivot,"depth":depth},array=a[:],active=[hi],
              explanation=f"Choose last element {pivot} as pivot. Partition {lo}..{hi}.")
        i=lo-1
        for j in range(lo,hi):
            _step(steps,5,f"arr[{j}]={a[j]}<=pivot({pivot})?",f"Compare arr[{j}]={a[j]} with pivot",
                  {"i":i,"j":j,"pivot":pivot},array=a[:],active=[j],comparing=[hi],
                  explanation=f"{'Move left.' if a[j]<=pivot else 'Stay right.'}")
            if a[j]<=pivot:
                i+=1; a[i],a[j]=a[j],a[i]
                if i!=j:
                    _step(steps,6,f"swap arr[{i}]↔arr[{j}]",f"Swap {a[i]}↔{a[j]}",
                          {"i":i,"j":j},array=a[:],active=[i],comparing=[j],swap=True,
                          explanation="Swap smaller element left of pivot.")
        a[i+1],a[hi]=a[hi],a[i+1]
        _step(steps,8,f"pivot at {i+1}",f"Pivot {pivot} placed at {i+1}",
              {"pivot_pos":i+1},array=a[:],active=[i+1],sorted_idx=[i+1],swap=True,
              explanation=f"Pivot {pivot} at final position {i+1}.")
        qs(a,lo,i,depth+1); qs(a,i+2,hi,depth+1)
    qs(arr,0,len(arr)-1)
    _step(steps,10,f"return {arr}",f"Sorted:{arr}",{"result":str(arr)},
          array=arr[:],sorted_idx=list(range(len(arr))),output=str(arr),explanation="Quick Sort complete.")
    return steps

def _heap_sort_steps(code):
    arr=[12,11,13,5,6,7]; steps=[]; n=len(arr)
    _step(steps,1,f"arr={arr}","Initialize for Heap Sort",{"n":n},array=arr[:],
          explanation="Heap Sort: build max-heap then extract max repeatedly. O(n log n), O(1) space.")
    def heapify(a,size,i):
        largest=i; l=2*i+1; r=2*i+2
        _step(steps,3,f"heapify(i={i},val={a[i]})",f"Check node {i}",{"i":i,"val":a[i]},
              array=a[:],active=[i],explanation=f"Heapify subtree at index {i}.")
        if l<size and a[l]>a[largest]: largest=l
        if r<size and a[r]>a[largest]: largest=r
        if largest!=i:
            a[i],a[largest]=a[largest],a[i]
            _step(steps,6,f"swap arr[{i}]↔arr[{largest}]","Swap to fix heap",
                  {"i":i,"largest":largest},array=a[:],active=[largest],comparing=[i],swap=True,
                  explanation="Child > parent. Swap to restore heap property.")
            heapify(a,size,largest)
    for i in range(n//2-1,-1,-1): heapify(arr,n,i)
    _step(steps,8,"max-heap built",f"Max-heap:{arr}",{"heap":str(arr)},array=arr[:],
          explanation=f"Max-heap built. Root {arr[0]} is maximum.")
    for i in range(n-1,0,-1):
        arr[0],arr[i]=arr[i],arr[0]
        _step(steps,10,f"extract max {arr[i]}",f"Extract {arr[i]}, heap size={i}",
              {"extracted":arr[i],"heap_size":i},array=arr[:],active=[0],
              sorted_idx=list(range(i,n)),swap=True,
              explanation=f"Move root (max={arr[i]}) to sorted. Heap size={i}.")
        heapify(arr,i,0)
    _step(steps,12,"return arr",f"Sorted:{arr}",{"result":str(arr)},
          array=arr[:],sorted_idx=list(range(n)),output=str(arr),explanation="Heap Sort complete.")
    return steps

def _counting_sort_steps(code):
    arr=[4,2,2,8,3,3,1]; steps=[]; max_val=max(arr); count=[0]*(max_val+1)
    _step(steps,1,f"arr={arr}","Initialize Counting Sort",{"max_val":max_val},array=arr[:],
          explanation=f"Count occurrences of each value 0..{max_val}. O(n+k).")
    for v in arr: count[v]+=1
    _step(steps,3,f"count={count}","Count array built",{"count":str(count)},array=count[:],
          explanation=f"count[i] = times i appears. {count}")
    for i in range(1,max_val+1): count[i]+=count[i-1]
    _step(steps,5,f"prefix={count}","Prefix sums (positions)",{"prefix":str(count)},array=count[:],
          explanation="Prefix sum gives sorted position of each element.")
    out=[0]*len(arr)
    for v in reversed(arr):
        out[count[v]-1]=v; count[v]-=1
    _step(steps,7,f"sorted={out}",f"Result:{out}",{"result":str(out)},
          array=out[:],sorted_idx=list(range(len(out))),output=str(out),
          explanation="Counting Sort complete. Stable, O(n+k).")
    return steps

def _radix_sort_steps(code):
    arr=[170,45,75,90,802,24,2,66]; steps=[]; max_val=max(arr); exp=1; dp=0
    _step(steps,1,f"arr={arr}","Initialize Radix Sort",{"n":len(arr)},array=arr[:],
          explanation="Sort by individual digits LSD→MSD. O(d·n).")
    while max_val//exp>0:
        dp+=1; count=[0]*10; out=[0]*len(arr)
        for v in arr: count[(v//exp)%10]+=1
        _step(steps,4,f"exp={exp} digit pass {dp}",f"Sort by digit at place {exp}",
              {"exp":exp,"pass":dp,"count":str(count)},array=arr[:],
              explanation=f"Count digit at place {exp}: {count}")
        for i in range(1,10): count[i]+=count[i-1]
        for v in reversed(arr):
            out[count[(v//exp)%10]-1]=v; count[(v//exp)%10]-=1
        arr=out[:]
        _step(steps,7,f"after pass {dp}: {arr}",f"Pass {dp} result: {arr}",
              {"pass":dp,"arr":str(arr)},array=arr[:],explanation=f"After digit pass {dp}: {arr}")
        exp*=10
    _step(steps,8,f"return {arr}",f"Sorted:{arr}",{"result":str(arr)},
          array=arr[:],sorted_idx=list(range(len(arr))),output=str(arr),explanation="Radix Sort complete.")
    return steps

def _bucket_sort_steps(code):
    arr=[0.78,0.17,0.39,0.26,0.72,0.94,0.21]; steps=[]; n=len(arr)
    _step(steps,1,f"arr={arr}","Initialize Bucket Sort",{"n":n},array=[int(x*100) for x in arr],
          explanation="Distribute into buckets, sort each, concatenate. O(n) average.")
    buckets=[[] for _ in range(n)]
    for v in arr: buckets[int(v*n)].append(v)
    _step(steps,3,"buckets created",f"Distributed into {n} buckets",{"buckets":str([b for b in buckets if b])},
          array=[int(x*100) for x in arr],explanation="Each element in bucket floor(val*n).")
    for i,b in enumerate(buckets): buckets[i]=sorted(b)
    result=[x for b in buckets for x in b]
    _step(steps,5,f"sorted={result}","Sorted result",{"result":str(result)},
          array=[int(x*100) for x in result],sorted_idx=list(range(len(result))),
          output=str(result),explanation="Bucket Sort complete.")
    return steps

# ── SEARCH ───────────────────────────────────────────────────────────────────

def _linear_search_steps(code):
    arr=[5,3,8,1,9,2,7,4]; target=9; steps=[]
    _step(steps,1,f"arr={arr},target={target}","Linear Search",{"target":target},array=arr[:],
          explanation=f"Scan each element one by one. O(n). Looking for {target}.")
    for i,v in enumerate(arr):
        _step(steps,3,f"arr[{i}]={v}=={target}?",f"Check index {i}: val={v}",
              {"i":i,"val":v,"target":target},array=arr[:],active=[i],
              explanation=f"{'Found!' if v==target else f'No match. Next index.'}")
        if v==target:
            _step(steps,4,f"return {i}",f"Found {target} at index {i}!",
                  {"found_at":i},array=arr[:],active=[i],sorted_idx=[i],
                  output=f"Found at index {i}",explanation=f"Found after {i+1} comparisons.")
            return steps
    _step(steps,5,"return -1","Not found",{"result":-1},output="Not found: -1",
          explanation=f"Scanned all {len(arr)} elements. {target} not in array.")
    return steps

def _binary_search_steps(code):
    arr=[2,5,8,12,16,23,38,56,72,91]; target=23; steps=[]
    left,right=0,len(arr)-1
    _step(steps,1,f"arr={arr}",f"Binary Search for target={target}",
          {"target":target,"left":left,"right":right},array=arr[:],sorted_idx=list(range(len(arr))),
          explanation=f"Binary Search on sorted array. O(log n). Target={target}.")
    itr=0
    while left<=right:
        itr+=1; mid=(left+right)//2
        _step(steps,4,f"mid=({left}+{right})//2={mid},arr[mid]={arr[mid]}",
              f"Iter {itr}: mid={mid},val={arr[mid]}",
              {"left":left,"right":right,"mid":mid,"arr[mid]":arr[mid],"target":target},
              array=arr[:],active=[mid],comparing=[left,right],sorted_idx=list(range(len(arr))),
              explanation=f"Search [{left}..{right}]. Mid={mid}, val={arr[mid]}. Target={target}.")
        if arr[mid]==target:
            _step(steps,5,f"return {mid}",f"Found {target} at {mid}!",{"result":mid,"iters":itr},
                  array=arr[:],active=[mid],sorted_idx=list(range(len(arr))),
                  output=f"Found at index {mid} in {itr} iterations",
                  explanation=f"Found! {itr} iters vs {len(arr)} for linear.")
            return steps
        elif arr[mid]<target:
            left=mid+1
            _step(steps,7,f"left={left}",f"Search right [{left}..{right}]",
                  {"left":left,"right":right},array=arr[:],comparing=list(range(left,right+1)),
                  sorted_idx=list(range(len(arr))),explanation=f"arr[mid]<target. Move left to {left}.")
        else:
            right=mid-1
            _step(steps,9,f"right={right}",f"Search left [{left}..{right}]",
                  {"left":left,"right":right},array=arr[:],comparing=list(range(left,right+1)),
                  sorted_idx=list(range(len(arr))),explanation=f"arr[mid]>target. Move right to {right}.")
    _step(steps,10,"return -1","Not found",{"result":-1},output="Not found: -1",
          explanation="Search exhausted. Target not in array.")
    return steps

# ── RECURSION & BACKTRACKING ──────────────────────────────────────────────────

def _factorial_steps(code):
    steps=[]; call_stack=[]
    def fact(n):
        call_stack.append(f"factorial({n})")
        _step(steps,2,f"factorial({n})",f"Call factorial({n})",
              {"n":n,"depth":len(call_stack)},stack_state=call_stack[:],
              explanation=f"{'Base case: return 1.' if n<=1 else f'Recurse: {n}×factorial({n-1})'}")
        if n<=1: call_stack.pop(); return 1
        r=n*fact(n-1); call_stack.pop()
        _step(steps,4,f"return {n}×{r//n}={r}",f"factorial({n})={r}",
              {"n":n,"result":r},stack_state=call_stack[:],
              output=f"factorial({n})={r}" if n==5 else None,
              explanation=f"Return {n}×{r//n}={r}.")
        return r
    _step(steps,1,"factorial(5)","Compute 5!",{"n":5},
          explanation="Factorial: n!=n×(n-1)×...×1. Base: 0!=1. O(n).")
    fact(5); return steps

def _fibonacci_steps(code):
    steps=[]; call_stack=[]; outs=[]
    def fib(n,depth=0):
        call_stack.append(f"fib({n})")
        _step(steps,2,f"fibonacci({n})",f"Call fib({n}) depth={depth}",
              {"n":n,"depth":depth,"stack":len(call_stack)},stack_state=call_stack[:],
              explanation=f"{'Base: return '+str(n) if n<=1 else f'fib({n-1})+fib({n-2})'}")
        if n<=1: call_stack.pop(); return n
        a=fib(n-1,depth+1); b=fib(n-2,depth+1); r=a+b; call_stack.pop()
        _step(steps,4,f"return {a}+{b}={r}",f"fib({n})={r}",
              {"n":n,"fib_n_1":a,"fib_n_2":b,"result":r},stack_state=call_stack[:],
              explanation=f"fib({n})={a}+{b}={r}.")
        return r
    for i in range(7):
        v=fib(i); outs.append(f"fib({i})={v}")
        _step(steps,7,f'print("fib({i})={v}")',f"Output: fib({i})={v}",
              {"i":i,"result":v},output="\n".join(outs),explanation=f"fib({i})={v}.")
    return steps

def _tower_of_hanoi_steps(code):
    steps=[]; moves=[]
    _step(steps,1,"hanoi(3,'A','C','B')","Tower of Hanoi: 3 disks A→C via B",
          {"disks":3},explanation="Move n disks A→C using B. 2^n-1 moves. O(2^n).")
    def hanoi(n,src,tgt,aux,d=0):
        if n==0: return
        hanoi(n-1,src,aux,tgt,d+1)
        moves.append(f"disk {n}: {src}→{tgt}")
        _step(steps,3,f"move disk {n}: {src}→{tgt}",f"Move disk {n} from {src} to {tgt}",
              {"disk":n,"from":src,"to":tgt,"move":len(moves)},
              stack_state=moves[-6:],output="\n".join(moves),
              explanation=f"Move #{len(moves)}: disk {n} from {src} to {tgt}.")
        hanoi(n-1,aux,tgt,src,d+1)
    hanoi(3,'A','C','B'); return steps

def _subsets_steps(code):
    steps=[]; nums=[1,2,3]; all_s=[]
    _step(steps,1,f"nums={nums}","Generate all subsets",{"n":len(nums)},
          explanation=f"2^{len(nums)}={2**len(nums)} subsets via backtracking.")
    def bt(start,cur):
        all_s.append(cur[:])
        _step(steps,3,f"add {cur}",f"Subset: {cur}",{"current":str(cur),"total":len(all_s)},
              stack_state=[str(s) for s in all_s],output="\n".join(str(s) for s in all_s),
              explanation=f"Add {cur}. Found {len(all_s)} subsets.")
        for i in range(start,len(nums)):
            cur.append(nums[i])
            _step(steps,4,f"choose {nums[i]}",f"Add {nums[i]}",{"current":str(cur)},
                  explanation=f"Choose {nums[i]}.")
            bt(i+1,cur); cur.pop()
            _step(steps,6,f"backtrack",f"Remove {nums[i]}",{"current":str(cur)},
                  explanation=f"Backtrack: remove {nums[i]}.")
    bt(0,[])
    _step(steps,7,f"return {len(all_s)} subsets","All subsets found",{"total":len(all_s)},
          output="\n".join(str(s) for s in all_s),explanation=f"All {2**len(nums)} subsets generated.")
    return steps

def _permutations_steps(code):
    steps=[]; nums=[1,2,3]; all_p=[]
    _step(steps,1,f"nums={nums}","Generate all permutations",{"n":len(nums)},
          explanation=f"{len(nums)}!=6 permutations via backtracking.")
    def bt(cur,rem):
        if not rem:
            all_p.append(cur[:]); _step(steps,3,f"found {cur}",f"Perm: {cur}",
              {"perm":str(cur),"total":len(all_p)},output="\n".join(str(p) for p in all_p),
              explanation=f"Permutation #{len(all_p)}: {cur}")
            return
        for i,v in enumerate(rem):
            cur.append(v)
            _step(steps,5,f"choose {v}",f"Add {v}",{"current":str(cur)},explanation=f"Choose {v}.")
            bt(cur,rem[:i]+rem[i+1:]); cur.pop()
    bt([],nums)
    _step(steps,7,f"return {len(all_p)} perms","All permutations",{"total":len(all_p)},
          output="\n".join(str(p) for p in all_p),explanation=f"{len(all_p)} permutations found.")
    return steps

def _combination_sum_steps(code):
    cands=[2,3,6,7]; target=7; steps=[]; results=[]
    _step(steps,1,f"cands={cands},target={target}","Combination Sum",
          {"target":target},explanation=f"Find all combinations summing to {target}. Elements reusable.")
    def bt(start,cur,rem):
        if rem==0:
            results.append(cur[:])
            _step(steps,4,f"found:{cur}",f"Valid: {cur}",{"combo":str(cur),"total":len(results)},
                  output="\n".join(str(r) for r in results),explanation=f"Sum={target}! Combo {cur} valid.")
            return
        for i in range(start,len(cands)):
            if cands[i]>rem: break
            cur.append(cands[i])
            _step(steps,6,f"try {cands[i]},rem={rem-cands[i]}",f"Add {cands[i]}",
                  {"chosen":cands[i],"remaining":rem-cands[i]},explanation=f"Try {cands[i]}. Need {rem-cands[i]} more.")
            bt(i,cur,rem-cands[i]); cur.pop()
    bt(0,[],target)
    _step(steps,8,f"return {results}",f"{len(results)} combinations",{"total":len(results)},
          output="\n".join(str(r) for r in results),explanation=f"All combos summing to {target}.")
    return steps

def _n_queens_steps(code):
    n=4; steps=[]; solutions=[]; board=[]
    _step(steps,1,f"n={n}",f"Solve {n}-Queens",{"n":n},
          explanation=f"Place {n} queens on {n}×{n} board so none attack. Backtracking.")
    def safe(row,col,placed):
        for r,c in placed:
            if c==col or abs(r-row)==abs(c-col): return False
        return True
    def solve(row,placed):
        if row==n:
            solutions.append(placed[:])
            bstr=['.'*c+'Q'+'.'*(n-c-1) for r,c in sorted(placed)]
            _step(steps,5,f"solution #{len(solutions)}",f"Queens:{placed}",
                  {"solution":str(placed),"total":len(solutions)},stack_state=bstr,
                  output=f"Solution {len(solutions)}: {placed}",explanation=f"Valid #{len(solutions)}: {placed}.")
            return
        for col in range(n):
            _step(steps,3,f"try ({row},{col})",f"Row {row}: col {col}",
                  {"row":row,"col":col},
                  explanation=f"{'Safe! Place queen.' if safe(row,col,placed) else 'Conflict. Skip.'}")
            if safe(row,col,placed):
                placed.append((row,col)); solve(row+1,placed); placed.pop()
    solve(0,[])
    _step(steps,7,f"{len(solutions)} solutions",f"{n}-Queens: {len(solutions)} solutions",
          {"total":len(solutions)},output=f"Solutions for {n}-Queens: {len(solutions)}",
          explanation=f"Found {len(solutions)} valid arrangements.")
    return steps

# ── TWO POINTER ───────────────────────────────────────────────────────────────

def _two_sum_ii_steps(code):
    arr=[2,7,11,15]; target=9; steps=[]; l,r=0,len(arr)-1
    _step(steps,1,f"arr={arr},target={target}","Two Sum II — two pointers",
          {"target":target,"left":l,"right":r},array=arr[:],sorted_idx=list(range(len(arr))),
          explanation=f"Sorted array, two pointers. O(n) time O(1) space. Find pair summing to {target}.")
    while l<r:
        s=arr[l]+arr[r]
        _step(steps,4,f"arr[{l}]+arr[{r}]={arr[l]}+{arr[r]}={s}",f"Sum={s} vs target={target}",
              {"left":l,"right":r,"sum":s,"target":target},array=arr[:],active=[l],comparing=[r],
              sorted_idx=list(range(len(arr))),
              explanation=f"Sum={s}. {'Found!' if s==target else ('Too large, move right left.' if s>target else 'Too small, move left right.')}")
        if s==target:
            _step(steps,5,f"return [{l+1},{r+1}]",f"Found! indices {l+1},{r+1}",
                  {"i1":l+1,"i2":r+1,"v1":arr[l],"v2":arr[r]},array=arr[:],active=[l,r],
                  sorted_idx=list(range(len(arr))),output=f"[{l+1},{r+1}]: {arr[l]}+{arr[r]}={target}",
                  explanation=f"arr[{l}]+arr[{r}]={target}. Return 1-indexed [{l+1},{r+1}].")
            return steps
        elif s<target: l+=1
        else: r-=1
    return steps

def _trapping_rain_water_steps(code):
    h=[0,1,0,2,1,0,1,3,2,1,2,1]; steps=[]; n=len(h)
    _step(steps,1,f"h={h}","Trapping Rain Water",{"n":n},array=h[:],
          explanation="Two-pointer: track left_max and right_max. O(n) time O(1) space.")
    l,r=0,n-1; lm=rm=water=0
    while l<r:
        if h[l]<=h[r]:
            if h[l]>=lm:
                lm=h[l]
                _step(steps,5,f"lm={lm}",f"Update left_max={lm}",
                      {"left":l,"right":r,"left_max":lm,"water":water},array=h[:],active=[l],
                      explanation=f"h[{l}]={h[l]}>=left_max. Update lm={lm}.")
            else:
                water+=lm-h[l]
                _step(steps,7,f"water+={lm}-{h[l]}={lm-h[l]}",f"Trap {lm-h[l]} at [{l}]. Total={water}",
                      {"left":l,"left_max":lm,"trapped":lm-h[l],"total":water},array=h[:],active=[l],
                      explanation=f"Water at {l}=lm({lm})-h({h[l]})={lm-h[l]}. Total={water}.")
            l+=1
        else:
            if h[r]>=rm:
                rm=h[r]
                _step(steps,10,f"rm={rm}",f"Update right_max={rm}",
                      {"left":l,"right":r,"right_max":rm,"water":water},array=h[:],comparing=[r],
                      explanation=f"h[{r}]>=right_max. Update rm={rm}.")
            else:
                water+=rm-h[r]
                _step(steps,12,f"water+={rm}-{h[r]}={rm-h[r]}",f"Trap {rm-h[r]} at [{r}]. Total={water}",
                      {"right":r,"right_max":rm,"total":water},array=h[:],comparing=[r],
                      explanation=f"Water at {r}=rm({rm})-h({h[r]})={rm-h[r]}. Total={water}.")
            r-=1
    _step(steps,13,f"return {water}",f"Total water={water}",{"answer":water},output=str(water),
          explanation=f"Total trapped rainwater={water} units.")
    return steps

def _container_with_water_steps(code):
    h=[1,8,6,2,5,4,8,3,7]; steps=[]; n=len(h); l,r=0,n-1; mx=0
    _step(steps,1,f"h={h}","Container With Most Water",{"n":n},array=h[:],
          explanation="Two pointers O(n). Find two lines forming max-area container.")
    while l<r:
        w=min(h[l],h[r])*(r-l)
        if w>mx: mx=w
        _step(steps,4,f"area=min({h[l]},{h[r]})*({r}-{l})={w}",f"Area={w}, max={mx}",
              {"left":l,"right":r,"area":w,"max":mx},array=h[:],active=[l],comparing=[r],
              explanation=f"Width={r-l},height={min(h[l],h[r])},area={w}. Max={mx}.")
        if h[l]<h[r]: l+=1
        else: r-=1
    _step(steps,6,f"return {mx}",f"Max area={mx}",{"answer":mx},output=str(mx),
          explanation=f"Maximum container area={mx}.")
    return steps

def _move_zeroes_steps(code):
    arr=[0,1,0,3,12]; steps=[]; write=0
    _step(steps,1,f"arr={arr}","Move Zeroes to end",{"n":len(arr)},array=arr[:],
          explanation="Two-pointer: write pointer tracks next non-zero position. O(n).")
    for read in range(len(arr)):
        _step(steps,3,f"arr[{read}]={arr[read]}!=0?",f"Read={read},write={write}",
              {"read":read,"write":write,"val":arr[read]},array=arr[:],active=[write],comparing=[read],
              explanation=f"{'Non-zero: write at pos '+str(write) if arr[read]!=0 else 'Zero: skip.'}")
        if arr[read]!=0:
            arr[write],arr[read]=arr[read],arr[write]
            if write!=read:
                _step(steps,5,f"swap arr[{write}]↔arr[{read}]",f"Moved {arr[write]}. Array:{arr}",
                      {"write":write,"read":read},array=arr[:],active=[write],swap=True,
                      explanation=f"Swapped non-zero to write pos. Array:{arr}")
            write+=1
    _step(steps,6,"done",f"Result:{arr}",{"result":str(arr)},array=arr[:],output=str(arr),
          explanation=f"Non-zeroes at front, zeroes at end: {arr}")
    return steps

def _three_sum_steps(code):
    nums=[-1,0,1,2,-1,-4]; steps=[]; results=[]; nums.sort()
    _step(steps,1,f"sorted={nums}","3Sum: find triplets summing to 0",{"n":len(nums)},array=nums[:],
          explanation="Sort, then two-pointer for each element. O(n²).")
    for i in range(len(nums)-2):
        if i>0 and nums[i]==nums[i-1]: continue
        l,r=i+1,len(nums)-1
        _step(steps,4,f"fix nums[{i}]={nums[i]}",f"Fix {nums[i]}, two-pointer [{i+1}..{len(nums)-1}]",
              {"i":i,"fixed":nums[i]},array=nums[:],active=[i],
              explanation=f"Fix nums[{i}]={nums[i]}. Two-pointer on rest.")
        while l<r:
            total=nums[i]+nums[l]+nums[r]
            _step(steps,6,f"{nums[i]}+{nums[l]}+{nums[r]}={total}",f"Sum={total}",
                  {"i_val":nums[i],"l_val":nums[l],"r_val":nums[r],"sum":total},
                  array=nums[:],active=[i],comparing=[l,r],
                  explanation=f"{'Found triplet!' if total==0 else ('Sum>0, move right left.' if total>0 else 'Sum<0, move left right.')}")
            if total==0:
                results.append([nums[i],nums[l],nums[r]])
                _step(steps,7,f"found {results[-1]}",f"Triplet: {results[-1]}",
                      {"triplet":str(results[-1]),"total":len(results)},array=nums[:],active=[i,l,r],
                      output="\n".join(str(r2) for r2 in results),explanation=f"Found triplet #{len(results)}.")
                l+=1; r-=1
            elif total<0: l+=1
            else: r-=1
    _step(steps,10,f"return {results}",f"{len(results)} triplets",{"total":len(results)},
          output="\n".join(str(r2) for r2 in results),explanation=f"All {len(results)} zero-sum triplets.")
    return steps

# ── SLIDING WINDOW ────────────────────────────────────────────────────────────

def _max_sum_subarray_steps(code):
    arr=[2,1,5,1,3,2]; k=3; steps=[]; n=len(arr)
    _step(steps,1,f"arr={arr},k={k}",f"Max Sum Subarray of size {k}",{"k":k},array=arr[:],
          explanation=f"Sliding window size {k}. O(n).")
    ws=sum(arr[:k]); mx=ws
    _step(steps,3,f"initial window sum={ws}",f"First window {arr[:k]} sum={ws}",
          {"window":str(arr[:k]),"sum":ws,"max":mx},array=arr[:],active=list(range(k)),
          explanation=f"First window sum={ws}.")
    for i in range(k,n):
        ws+=arr[i]-arr[i-k]
        if ws>mx: mx=ws
        _step(steps,5,f"slide:+arr[{i}]={arr[i]},-arr[{i-k}]={arr[i-k]}",
              f"Window {arr[i-k+1:i+1]},sum={ws},max={mx}",
              {"window":str(arr[i-k+1:i+1]),"sum":ws,"max":mx},
              array=arr[:],active=list(range(i-k+1,i+1)),
              explanation=f"Slide: +{arr[i]}-{arr[i-k]}={ws}. Max={mx}.")
    _step(steps,7,f"return {mx}",f"Max subarray sum={mx}",{"answer":mx},output=str(mx),
          explanation=f"Max sum of size-{k} subarray={mx}.")
    return steps

def _longest_substring_steps(code):
    s="abcabcbb"; steps=[]; seen=set(); l=0; ml=0; ms=0
    _step(steps,1,f's="{s}"',"Longest Substring Without Repeating",{"n":len(s)},
          explanation="Sliding window: expand right, shrink left on duplicate. O(n).")
    for r in range(len(s)):
        _step(steps,3,f"right='{s[r]}'@{r}",f"Check '{s[r]}'",
              {"right":r,"char":s[r],"window":s[l:r]},
              explanation=f"'{s[r]}' {'already in window! Shrink.' if s[r] in seen else 'new, expand.'}")
        while s[r] in seen: seen.remove(s[l]); l+=1
        seen.add(s[r])
        if r-l+1>ml: ml=r-l+1; ms=l
        _step(steps,6,f"window='{s[l:r+1]}',len={r-l+1}",f"Window '{s[l:r+1]}',max={ml}",
              {"left":l,"right":r,"window":s[l:r+1],"max_len":ml},
              explanation=f"Window: '{s[l:r+1]}' len={r-l+1}. Max={ml} ('{s[ms:ms+ml]}').")
    _step(steps,7,f"return {ml}",f"Longest={ml} ('{s[ms:ms+ml]}')",
          {"answer":ml,"substr":s[ms:ms+ml]},output=f"Length={ml},Substr='{s[ms:ms+ml]}'",
          explanation=f"Longest substring without repeating: '{s[ms:ms+ml]}' len={ml}.")
    return steps

def _minimum_window_steps(code):
    s="ADOBECODEBANC"; t="ABC"; steps=[]; need=Counter(t); window={}; formed=0; req=len(need)
    l=0; ml=float('inf'); mw=""
    _step(steps,1,f's="{s}",t="{t}"',"Minimum Window Substring",{"required":dict(need)},
          explanation=f"Smallest window in s containing all of t='{t}'. O(n).")
    for r in range(len(s)):
        c=s[r]; window[c]=window.get(c,0)+1
        if c in need and window[c]==need[c]: formed+=1
        while formed==req:
            w=s[l:r+1]
            if r-l+1<ml: ml=r-l+1; mw=w
            _step(steps,8,f"valid '{w}'",f"Valid window '{w}' min='{mw}'",
                  {"window":w,"min":mw},explanation=f"'{w}' has all of '{t}'. Shrink from left.")
            lc=s[l]; window[lc]-=1
            if lc in need and window[lc]<need[lc]: formed-=1
            l+=1
        _step(steps,5,f"r={r},'{s[r]}'",f"Expand to '{s[l:r+1]}'",
              {"left":l,"right":r,"formed":formed,"req":req},
              explanation=f"Added '{s[r]}'. Formed={formed}/{req}.")
    _step(steps,10,f"return '{mw}'",f"Min window='{mw}'",{"answer":mw,"len":ml},
          output=f"'{mw}' (len {ml})",explanation=f"Minimum window substring='{mw}'.")
    return steps

# ── STACK ALGORITHMS ──────────────────────────────────────────────────────────

def _stack_ops_steps(code):
    steps=[]; stack=[]
    ops=[("push",10),("push",20),("push",30),("pop",None),("push",40),("peek",None),("pop",None)]
    _step(steps,1,"s=Stack()","Create empty Stack (LIFO)",{"size":0},stack_state=[],
          explanation="Stack: Last In First Out. push/pop O(1).")
    for op,val in ops:
        if op=="push":
            stack.append(val)
            _step(steps,3,f"s.push({val})",f"Push {val}",
                  {"op":"push","val":val,"size":len(stack),"top":stack[-1]},
                  stack_state=[str(x) for x in stack],explanation=f"push({val}): top now {stack[-1]}.")
        elif op=="pop":
            p=stack.pop()
            _step(steps,6,"s.pop()",f"Popped {p}",
                  {"op":"pop","popped":p,"size":len(stack),"top":stack[-1] if stack else None},
                  stack_state=[str(x) for x in stack],output=f"Popped:{p}",
                  explanation=f"pop(): removed {p}. New top:{stack[-1] if stack else 'empty'}.")
        elif op=="peek":
            _step(steps,9,"s.peek()",f"Peek→{stack[-1]}",
                  {"op":"peek","top":stack[-1],"size":len(stack)},
                  stack_state=[str(x) for x in stack],output=f"Peek:{stack[-1]}",
                  explanation=f"peek(): see {stack[-1]} without removing.")
    return steps

def _valid_parentheses_steps(code):
    s="({[]})"; steps=[]; stack=[]; pairs={')':'(','}':'{',']':'['}
    _step(steps,1,f's="{s}"',"Valid Parentheses",{"n":len(s)},stack_state=[],
          explanation="Push open brackets, pop+match on close. O(n).")
    for i,ch in enumerate(s):
        if ch in '({[':
            stack.append(ch)
            _step(steps,3,f"push '{ch}'",f"Open '{ch}' pushed",{"char":ch,"stack":str(stack)},
                  stack_state=stack[:],explanation=f"'{ch}' is opening. Push.")
        else:
            if stack and stack[-1]==pairs[ch]:
                p=stack.pop()
                _step(steps,6,f"'{p}' matches '{ch}' ✓",f"Matched '{p}{ch}'",
                      {"char":ch,"matched":p},stack_state=stack[:],explanation=f"Match! Pop '{p}'.")
            else:
                _step(steps,7,f"MISMATCH '{ch}'!","Invalid",{"char":ch},
                      stack_state=stack[:],output="False",explanation="No matching bracket. Invalid!")
                return steps
    valid=len(stack)==0
    _step(steps,9,f"return {valid}",f"Stack {'empty→valid' if valid else 'non-empty→invalid'}",
          {"valid":valid},stack_state=stack[:],output=str(valid),
          explanation=f"{'All matched → True' if valid else 'Unmatched → False'}.")
    return steps

def _next_greater_element_steps(code):
    arr=[4,5,2,10,8]; steps=[]; stack=[]; result=[-1]*len(arr)
    _step(steps,1,f"arr={arr}","Next Greater Element — monotonic stack",{"n":len(arr)},array=arr[:],
          explanation="Monotonic decreasing stack. O(n). Find next greater for each element.")
    for i in range(len(arr)-1,-1,-1):
        _step(steps,3,f"process arr[{i}]={arr[i]}",f"Process index {i}",
              {"i":i,"val":arr[i],"stack":str(stack)},array=arr[:],active=[i],
              explanation=f"Pop elements ≤ {arr[i]}.")
        while stack and stack[-1]<=arr[i]:
            _step(steps,4,f"pop {stack[-1]}",f"Pop {stack[-1]} (not greater)",
                  {"popped":stack[-1]},stack_state=[str(x) for x in stack],
                  explanation=f"Stack top {stack[-1]}≤{arr[i]}. Pop.")
            stack.pop()
        result[i]=stack[-1] if stack else -1
        _step(steps,6,f"NGE[{i}]={result[i]}",f"NGE for {arr[i]} is {result[i]}",
              {"i":i,"val":arr[i],"nge":result[i]},array=arr[:],active=[i],
              stack_state=[str(x) for x in stack],
              explanation=f"NGE of {arr[i]}={'none' if result[i]==-1 else result[i]}.")
        stack.append(arr[i])
    _step(steps,8,f"return {result}",f"NGE array:{result}",{"result":str(result)},
          array=result[:],output=str(result),explanation=f"Next Greater Elements:{result}")
    return steps

def _daily_temperatures_steps(code):
    temps=[73,74,75,71,69,72,76,73]; steps=[]; stack=[]; result=[0]*len(temps)
    _step(steps,1,f"temps={temps}","Daily Temperatures — monotonic stack",{"n":len(temps)},
          array=temps[:],explanation="For each day find next warmer day. O(n).")
    for i,t in enumerate(temps):
        _step(steps,3,f"temp[{i}]={t}°",f"Day {i}: {t}°",{"i":i,"temp":t,"stack":str(stack)},
              array=temps[:],active=[i],explanation=f"Day {i}: {t}°. Pop colder days.")
        while stack and temps[stack[-1]]<t:
            j=stack.pop(); result[j]=i-j
            _step(steps,5,f"day {j} waited {i-j}",f"Day {j}({temps[j]}°)→wait {i-j} days",
                  {"day":j,"wait":i-j},array=temps[:],active=[i],comparing=[j],
                  explanation=f"Day {j}({temps[j]}°) waited {i-j} day(s) for warmer {t}°.")
        stack.append(i)
    _step(steps,7,f"return {result}",f"Wait times:{result}",{"result":str(result)},
          array=result[:],output=str(result),explanation=f"Days to wait for warmer temp:{result}")
    return steps

def _evaluate_postfix_steps(code):
    expr="231*+9-"; steps=[]; stack=[]
    _step(steps,1,f'expr="{expr}"',"Evaluate Postfix (RPN)",{"expr":expr},stack_state=[],
          explanation="Operators come after operands. Use stack. O(n).")
    for ch in expr:
        if ch.isdigit():
            stack.append(int(ch))
            _step(steps,3,f"push {ch}",f"Operand '{ch}'→push",{"char":ch,"stack":str(stack)},
                  stack_state=[str(x) for x in stack],explanation=f"'{ch}' is number. Push {ch}.")
        else:
            b=stack.pop(); a=stack.pop()
            r={'+':a+b,'-':a-b,'*':a*b,'/':int(a/b)}[ch]
            stack.append(r)
            _step(steps,6,f"{a}{ch}{b}={r}",f"Apply '{ch}': {a}{ch}{b}={r}",
                  {"op":ch,"a":a,"b":b,"result":r},stack_state=[str(x) for x in stack],
                  explanation=f"Pop {b} and {a}. Compute {a}{ch}{b}={r}. Push {r}.")
    _step(steps,7,f"return {stack[0]}",f"Result={stack[0]}",{"answer":stack[0]},
          output=str(stack[0]),explanation=f"'{expr}'={stack[0]}.")
    return steps

def _largest_rectangle_steps(code):
    heights=[2,1,5,6,2,3]; steps=[]; stack=[]; mx=0
    _step(steps,1,f"heights={heights}","Largest Rectangle in Histogram",{"n":len(heights)},
          array=heights[:],explanation="Monotonic increasing stack. O(n).")
    for i,h in enumerate(heights+[0]):
        _step(steps,3,f"h[{i}]={h}",f"Height {h} at {i}",
              {"i":i,"h":h,"stack":str(stack),"max":mx},
              array=heights[:],active=[min(i,len(heights)-1)],
              explanation=f"{'Smaller→pop and compute.' if stack and heights[stack[-1]]>h else 'Push.'}")
        while stack and (i==len(heights) or heights[stack[-1]]>h):
            ht=heights[stack.pop()]; w=i if not stack else i-stack[-1]-1; a=ht*w
            if a>mx: mx=a
            _step(steps,5,f"area={ht}×{w}={a}",f"Bar h={ht},w={w},area={a},max={mx}",
                  {"height":ht,"width":w,"area":a,"max":mx},array=heights[:],
                  explanation=f"Rectangle: h={ht},w={w},area={a}. Max={mx}.")
        if i<len(heights): stack.append(i)
    _step(steps,7,f"return {mx}",f"Largest rectangle={mx}",{"answer":mx},output=str(mx),
          explanation=f"Largest histogram rectangle area={mx}.")
    return steps

# ── LINKED LIST ───────────────────────────────────────────────────────────────

def _reverse_linked_list_steps(code):
    vals=[1,2,3,4,5]; steps=[]; prev=None
    _step(steps,1,f"head→{' → '.join(map(str,vals))}→None","Reverse Linked List",
          {"length":len(vals)},array=vals[:],explanation="Three pointers: prev,curr,next. O(n).")
    for i,v in enumerate(vals):
        nxt=vals[i+1] if i+1<len(vals) else None
        _step(steps,3,f"curr={v},prev={prev},next={nxt}",f"Reverse pointer at {v}",
              {"curr":v,"prev":prev,"next":nxt},array=vals[:],active=[i],
              explanation=f"Save next={nxt}. Point {v}.next→{prev}. Advance pointers.")
        prev=v
    rev=list(reversed(vals))
    _step(steps,6,f"head→{' → '.join(map(str,rev))}→None",f"Reversed:{rev}",
          {"result":str(rev)},array=rev[:],sorted_idx=list(range(len(rev))),output=str(rev),
          explanation=f"Reversal done. New head={rev[0]}.")
    return steps

def _detect_cycle_steps(code):
    vals=[3,2,0,-4]; steps=[]; slow=fast=0
    _step(steps,1,f"List:{vals} (cycle at idx 1)","Detect Cycle — Floyd's Algorithm",
          {"n":len(vals)},array=vals[:],
          explanation="Slow moves 1 step, fast moves 2. Meeting means cycle. O(n).")
    for step in range(1,8):
        slow=(slow+1)%len(vals); fast=(fast+2)%len(vals)
        _step(steps,4,f"slow={vals[slow]}@{slow},fast={vals[fast]}@{fast}",
              f"Step {step}: slow@{slow},fast@{fast}",
              {"step":step,"slow":slow,"slow_val":vals[slow],"fast":fast,"fast_val":vals[fast]},
              array=vals[:],active=[slow],comparing=[fast],
              explanation=f"Slow@{slow}({vals[slow]}). Fast@{fast}({vals[fast]}). {'MEET! Cycle!' if slow==fast else 'Not met.'}")
        if slow==fast:
            _step(steps,6,"slow==fast → cycle!",f"Cycle detected at index {slow}",
                  {"meeting_point":slow},array=vals[:],active=[slow],output="True — cycle exists",
                  explanation=f"Met at index {slow}. Cycle confirmed!")
            return steps
    _step(steps,7,"return False","No cycle",{"result":False},output="False",
          explanation="Fast reached None. No cycle.")
    return steps

def _merge_sorted_lists_steps(code):
    l1=[1,2,4]; l2=[1,3,4]; steps=[]; merged=[]; i=j=0
    _step(steps,1,f"l1={l1},l2={l2}","Merge Two Sorted Linked Lists",
          {"l1":str(l1),"l2":str(l2)},explanation="Compare heads, pick smaller. O(n+m).")
    while i<len(l1) and j<len(l2):
        _step(steps,3,f"l1[{i}]={l1[i]} vs l2[{j}]={l2[j]}",
              f"Pick {min(l1[i],l2[j])}",{"l1_ptr":l1[i],"l2_ptr":l2[j],"merged":str(merged)},
              array=merged[:] if merged else [],
              explanation=f"{'l1['+str(i)+']='+str(l1[i])+' ≤' if l1[i]<=l2[j] else 'l2['+str(j)+']='+str(l2[j])+' <'} pick from {'l1' if l1[i]<=l2[j] else 'l2'}.")
        if l1[i]<=l2[j]: merged.append(l1[i]); i+=1
        else: merged.append(l2[j]); j+=1
    merged.extend(l1[i:]); merged.extend(l2[j:])
    _step(steps,6,f"return {merged}",f"Merged:{merged}",{"result":str(merged)},
          array=merged[:],sorted_idx=list(range(len(merged))),output=str(merged),
          explanation=f"Merged sorted list:{merged}")
    return steps

def _lru_cache_steps(code):
    steps=[]; cache={}; order=[]; cap=3
    ops=[("put",1,1),("put",2,2),("put",3,3),("get",1,None),("put",4,4),("get",2,None),("get",3,None)]
    _step(steps,1,f"LRUCache(cap={cap})","LRU Cache",{"capacity":cap},stack_state=[],
          explanation=f"O(1) get/put via HashMap+Doubly Linked List. Capacity={cap}.")
    for op,key,val in ops:
        if op=="put":
            if key in cache: order.remove(key)
            elif len(cache)>=cap:
                lru=order.pop(0); del cache[lru]
                _step(steps,4,f"evict key={lru}",f"Cache full! Evict LRU key={lru}",
                      {"evicted":lru},stack_state=[f"{k}:{v}" for k,v in cache.items()],
                      explanation=f"Evict least recently used key={lru}.")
            cache[key]=val; order.append(key)
            _step(steps,3,f"put({key},{val})",f"Insert key={key}",
                  {"key":key,"val":val,"size":len(cache),"order":str(order)},
                  stack_state=[f"{k}:{v}" for k,v in cache.items()],
                  explanation=f"put({key},{val}). Cache:{dict(cache)}. Order:{order}")
        elif op=="get":
            if key in cache:
                order.remove(key); order.append(key)
                _step(steps,6,f"get({key})={cache[key]}",f"HIT! key={key}→{cache[key]}",
                      {"key":key,"val":cache[key]},
                      stack_state=[f"{k}:{v}" for k,v in cache.items()],
                      output=f"get({key})={cache[key]}",explanation=f"Cache HIT. Move to MRU.")
            else:
                _step(steps,7,f"get({key})=-1",f"MISS! key={key} not found",{"key":key},
                      stack_state=[f"{k}:{v}" for k,v in cache.items()],
                      output=f"get({key})=-1",explanation=f"Cache MISS. Return -1.")
    return steps

# ── TREE ALGORITHMS ───────────────────────────────────────────────────────────

def _tree_dfs_steps(code):
    tree={4:[2,6],2:[1,3],6:[5,7],1:[],3:[],5:[],7:[]}; steps=[]; inorder=[]; preorder=[]
    _step(steps,1,"root=4 (BST)","Binary Tree DFS Traversals",{"root":4},
          explanation="Inorder(L-N-R), Preorder(N-L-R). O(n).")
    def ino(node):
        if not tree.get(node) and node in tree:
            for c in tree.get(node,[]): ino(c)
        children=tree.get(node,[])
        if children: ino(children[0])
        inorder.append(node)
        _step(steps,3,f"inorder visit {node}",f"Inorder: {node}",{"node":node,"inorder":str(inorder)},
              stack_state=[str(x) for x in inorder],explanation=f"Inorder visit {node}. Result:{inorder}")
        if len(children)>1: ino(children[1])
    def pre(node):
        preorder.append(node)
        _step(steps,6,f"preorder visit {node}",f"Preorder: {node}",{"node":node,"preorder":str(preorder)},
              stack_state=[str(x) for x in preorder],explanation=f"Preorder visit {node} first. Result:{preorder}")
        for c in tree.get(node,[]): pre(c)
    ino(4)
    _step(steps,4,f"inorder={inorder}",f"Inorder complete:{inorder}",{"inorder":str(inorder)},
          output=f"Inorder:{inorder} (sorted for BST!)",explanation=f"BST inorder={inorder} is sorted!")
    pre(4)
    _step(steps,7,f"preorder={preorder}",f"Preorder:{preorder}",{"preorder":str(preorder)},
          output=f"Inorder:{inorder}\nPreorder:{preorder}",explanation=f"Preorder:{preorder}.")
    return steps

def _tree_bfs_steps(code):
    tree={1:[2,3],2:[4,5],3:[6,7],4:[],5:[],6:[],7:[]}; steps=[]; visited=[]; q=deque([1]); lv=0
    _step(steps,1,"root=1","Binary Tree BFS (Level Order)",{"root":1},stack_state=["1"],
          explanation="Visit level by level using queue. O(n).")
    while q:
        ls=len(q); ln=[]
        for _ in range(ls):
            node=q.popleft(); visited.append(node); ln.append(node)
            for c in tree.get(node,[]): q.append(c)
        _step(steps,4,f"level {lv}:{ln}",f"Level {lv}:{ln}",
              {"level":lv,"nodes":str(ln),"queue":str(list(q))},
              stack_state=[str(x) for x in visited],output=f"Level {lv}:{ln}",
              explanation=f"Level {lv}:{ln}. Next queue:{list(q)}")
        lv+=1
    _step(steps,6,f"BFS={visited}",f"Full BFS:{visited}",{"result":str(visited)},
          output=f"BFS:{visited}",explanation=f"Level-order:{visited}")
    return steps

def _tree_height_steps(code):
    tree={1:[2,3],2:[4,5],3:[6],4:[],5:[7],6:[],7:[]}; steps=[]
    _step(steps,1,"root=1","Height of Binary Tree",{"root":1},
          explanation="Longest root-to-leaf path. Recursive DFS. O(n).")
    def height(node,depth=0):
        if not tree.get(node):
            _step(steps,3,f"leaf {node}@depth={depth}",f"Leaf {node}",{"node":node,"depth":depth},
                  explanation=f"Leaf node {node}. Return 0.")
            return 0
        _step(steps,4,f"height({node})",f"Recurse from {node}",{"node":node,"depth":depth},
              explanation=f"height({node})=1+max(children heights).")
        h=1+max(height(c,depth+1) for c in tree[node])
        _step(steps,5,f"height({node})={h}",f"Height of {node}={h}",{"node":node,"height":h},
              explanation=f"height({node})={h}.")
        return h
    h=height(1)
    _step(steps,6,f"return {h}",f"Tree height={h}",{"height":h},output=str(h),
          explanation=f"Tree height={h} (longest root-to-leaf path).")
    return steps

def _lca_steps(code):
    parent={1:None,2:1,3:1,4:2,5:2,6:3,7:3}; steps=[]; p,q=5,6
    _step(steps,1,f"LCA({p},{q})","Lowest Common Ancestor",{"p":p,"q":q},
          explanation=f"Lowest node with both {p} and {q} as descendants. O(n).")
    def ancs(node):
        path=[]
        while node: path.append(node); node=parent[node]
        return path
    pp=ancs(p); pq=ancs(q)
    _step(steps,3,f"ancestors({p})={pp}",f"Path {p}→root:{pp}",{"ancestors":str(pp)},
          explanation=f"Ancestors of {p}:{pp}")
    _step(steps,4,f"ancestors({q})={pq}",f"Path {q}→root:{pq}",{"ancestors":str(pq)},
          explanation=f"Ancestors of {q}:{pq}")
    sp=set(pp)
    for node in pq:
        if node in sp:
            _step(steps,6,f"LCA={node}",f"First common ancestor={node}",
                  {"lca":node},output=f"LCA({p},{q})={node}",
                  explanation=f"Node {node} is first in {q}'s path also in {p}'s path. LCA={node}.")
            return steps
    return steps

def _validate_bst_steps(code):
    tree={4:[2,6],2:[1,3],6:[5,7],1:[],3:[],5:[],7:[]}; steps=[]
    _step(steps,1,"root=4","Validate BST",{"root":4},
          explanation="BST: left<node<right. Check with min/max bounds. O(n).")
    def validate(node,mn=float('-inf'),mx=float('inf'),d=0):
        ok=mn<node<mx
        _step(steps,3,f"validate({node},min={mn},max={mx})",
              f"Node {node}: {mn}<{node}<{mx}? {'✓' if ok else '✗'}",
              {"node":node,"min":mn,"max":mx,"valid":ok,"depth":d},
              explanation=f"{'Valid' if ok else 'INVALID'}: {node} {'satisfies' if ok else 'violates'} ({mn},{mx}).")
        if not ok: return False
        ch=tree.get(node,[])
        if ch:
            if not validate(ch[0],mn,node,d+1): return False
            if len(ch)>1 and not validate(ch[1],node,mx,d+1): return False
        return True
    r=validate(4)
    _step(steps,5,f"return {r}",f"BST valid={r}",{"result":r},output=str(r),
          explanation=f"Tree is {'valid BST' if r else 'NOT valid BST'}.")
    return steps

# ── HEAP / PRIORITY QUEUE ────────────────────────────────────────────────────

def _heapify_steps(code):
    arr=[3,9,2,1,4,5]; steps=[]; n=len(arr)
    _step(steps,1,f"arr={arr}","Heapify — build max-heap",{"n":n},array=arr[:],
          explanation="Build max-heap from array in O(n) by heapifying from last non-leaf up.")
    for i in range(n//2-1,-1,-1):
        _step(steps,3,f"sift_down(i={i},val={arr[i]})",f"Sift down node {i}",{"i":i,"val":arr[i]},
              array=arr[:],active=[i],explanation=f"Heapify subtree at index {i}.")
        lg=i; l=2*i+1; r=2*i+2
        if l<n and arr[l]>arr[lg]: lg=l
        if r<n and arr[r]>arr[lg]: lg=r
        if lg!=i:
            arr[i],arr[lg]=arr[lg],arr[i]
            _step(steps,5,f"swap arr[{i}]↔arr[{lg}]","Swap to fix heap",{"i":i,"largest":lg},
                  array=arr[:],active=[i],comparing=[lg],swap=True,
                  explanation="Child>parent. Swap to restore heap property.")
    _step(steps,6,f"max_heap={arr}",f"Max-heap:{arr}",{"heap":str(arr)},
          array=arr[:],output=str(arr),explanation=f"Max-heap built. Root {arr[0]} is max.")
    return steps

def _kth_largest_steps(code):
    nums=[3,2,1,5,6,4]; k=2; steps=[]; heap=[]
    _step(steps,1,f"nums={nums},k={k}",f"Find {k}th largest",{"k":k},array=nums[:],
          explanation=f"Min-heap of size k. O(n log k). Root is kth largest.")
    for num in nums:
        heapq.heappush(heap,num)
        _step(steps,3,f"push {num}→heap={sorted(heap)}",f"Push {num}",
              {"num":num,"heap":str(sorted(heap))},array=sorted(heap,reverse=True),
              explanation=f"Push {num} into min-heap.")
        if len(heap)>k:
            rm=heapq.heappop(heap)
            _step(steps,5,f"pop {rm} (keep top-{k})",f"Remove min {rm}",
                  {"removed":rm,"heap":str(sorted(heap))},array=sorted(heap,reverse=True),
                  explanation=f"Heap size>{k}. Remove min({rm}). Keep {k} largest.")
    _step(steps,6,f"return {heap[0]}",f"{k}th largest={heap[0]}",{"answer":heap[0]},
          output=str(heap[0]),explanation=f"Min of size-{k} heap={heap[0]}={k}th largest.")
    return steps

def _top_k_frequent_steps(code):
    nums=[1,1,1,2,2,3]; k=2; steps=[]; count=Counter(nums); heap=[]
    _step(steps,1,f"nums={nums},k={k}",f"Top {k} Frequent",{"k":k},
          explanation=f"Count frequencies, use heap to find top {k}. O(n log k).")
    _step(steps,3,f"count={dict(count)}",f"Frequencies:{dict(count)}",{"freq":str(dict(count))},
          explanation=f"Element frequencies:{dict(count)}")
    for num,freq in count.items():
        heapq.heappush(heap,(freq,num))
        if len(heap)>k: heapq.heappop(heap)
        _step(steps,5,f"heap={heap}",f"Process ({num},freq={freq})",{"num":num,"freq":freq},
              explanation=f"Added ({num},{freq}). Heap:{heap}.")
    result=[x[1] for x in heap]
    _step(steps,6,f"return {result}",f"Top {k} frequent:{result}",{"answer":str(result)},
          output=str(result),explanation=f"Top {k} most frequent:{result}")
    return steps

def _median_finder_steps(code):
    nums=[5,15,1,3,8,7,9,2,6]; steps=[]; lo=[]; hi=[]; meds=[]
    _step(steps,1,f"nums={nums}","Median Finder — two heaps",{"n":len(nums)},
          explanation="Max-heap (lower), min-heap (upper). Median O(1), add O(log n).")
    for num in nums:
        heapq.heappush(lo,-num)
        heapq.heappush(hi,-heapq.heappop(lo))
        if len(hi)>len(lo): heapq.heappush(lo,-heapq.heappop(hi))
        med=-lo[0] if len(lo)>len(hi) else (-lo[0]+hi[0])/2
        meds.append(med)
        _step(steps,4,f"add {num}→median={med}",
              f"Added {num}. Lower max={-lo[0]}, Upper min={hi[0] if hi else 'N/A'}",
              {"added":num,"lower_max":-lo[0],"upper_min":hi[0] if hi else None,"median":med},
              array=[int(m) if m==int(m) else m for m in meds],
              output=f"Medians:{meds}",explanation=f"Add {num}. Median={med}.")
    _step(steps,6,f"median={meds[-1]}",f"Final median={meds[-1]}",{"median":meds[-1]},
          output=f"Final median:{meds[-1]}",explanation=f"Stream median={meds[-1]}.")
    return steps

# ── HASHING ───────────────────────────────────────────────────────────────────

def _two_sum_steps(code):
    nums=[2,7,11,15]; target=9; steps=[]; seen={}
    _step(steps,1,f"nums={nums},target={target}","Two Sum — HashMap",{"target":target},array=nums[:],
          explanation=f"For each num check if (target-num) seen. O(n) time+space.")
    for i,num in enumerate(nums):
        comp=target-num
        _step(steps,3,f"comp={target}-{num}={comp}",f"Need {comp} to pair with {num}",
              {"i":i,"num":num,"comp":comp,"map":str(seen)},array=nums[:],active=[i],
              explanation=f"Need {comp}. {'Found!' if comp in seen else 'Not in map yet.'}")
        if comp in seen:
            _step(steps,4,f"return [{seen[comp]},{i}]",f"Found![{seen[comp]},{i}]:{nums[seen[comp]]}+{num}={target}",
                  {"i1":seen[comp],"i2":i},array=nums[:],active=[seen[comp],i],
                  output=f"[{seen[comp]},{i}]",explanation=f"nums[{seen[comp]}]+nums[{i}]={target}.")
            return steps
        seen[num]=i
        _step(steps,6,f"map[{num}]={i}",f"Store {num}→{i}",{"map":str(seen)},
              explanation=f"Store {num} at index {i}.")
    return steps

def _group_anagrams_steps(code):
    words=["eat","tea","tan","ate","nat","bat"]; steps=[]; groups=defaultdict(list)
    _step(steps,1,f"words={words}","Group Anagrams",{"n":len(words)},
          explanation="Sort each word as key, group by key. O(n·k log k).")
    for word in words:
        key=''.join(sorted(word)); groups[key].append(word)
        _step(steps,3,f"key('{word}')='{key}'",f"'{word}'→key='{key}'",
              {"word":word,"key":key,"group":str(groups[key])},
              explanation=f"Sorted '{word}'='{key}'. Group:{groups[key]}")
    result=list(groups.values())
    _step(steps,5,f"return {result}","Grouped anagrams",{"groups":len(result)},
          output="\n".join(str(g) for g in result),explanation=f"{len(result)} anagram groups.")
    return steps

def _longest_consecutive_steps(code):
    nums=[100,4,200,1,3,2]; steps=[]; num_set=set(nums); best=0
    _step(steps,1,f"nums={nums}","Longest Consecutive Sequence",{"n":len(nums)},
          explanation="HashSet + find sequence starts. O(n).")
    _step(steps,2,f"set={num_set}","HashSet built",{"set_size":len(num_set)},
          explanation=f"O(1) lookup: {num_set}")
    for num in num_set:
        if num-1 not in num_set:
            curr=num; length=0
            _step(steps,4,f"start:{num}",f"Sequence starts at {num}",{"start":num},
                  explanation=f"{num} has no predecessor → sequence start.")
            while curr in num_set: curr+=1; length+=1
            best=max(best,length)
            _step(steps,6,f"seq [{num}..{curr-1}] len={length}",f"Length {length}",
                  {"start":num,"end":curr-1,"length":length,"best":best},
                  explanation=f"Sequence {num}..{curr-1} length={length}. Best={best}.")
    _step(steps,7,f"return {best}",f"Longest consecutive={best}",{"answer":best},
          output=str(best),explanation=f"Longest consecutive sequence={best}.")
    return steps

def _subarray_sum_k_steps(code):
    nums=[1,1,1,2,3]; k=2; steps=[]; pmap={0:1}; ps=0; count=0
    _step(steps,1,f"nums={nums},k={k}","Subarray Sum Equals K",{"k":k,"prefix_map":"{0:1}"},
          explanation=f"Prefix sum+hashmap. Count subarrays summing to {k}. O(n).")
    for i,num in enumerate(nums):
        ps+=num; need=ps-k
        _step(steps,4,f"ps={ps},need={need}",
              f"Index {i}: ps={ps}, need={need} ({'found '+str(pmap[need]) if need in pmap else 'not found'})",
              {"i":i,"ps":ps,"need":need,"count":count},
              explanation=f"ps={ps}. If {need} in map, those subarrays sum to {k}.")
        if need in pmap:
            count+=pmap[need]
            _step(steps,5,f"count+={pmap[need]}→{count}",f"Found {pmap[need]} subarray(s)",
                  {"count":count},output=f"count={count}",
                  explanation=f"pmap[{need}]={pmap[need]}→count={count}.")
        pmap[ps]=pmap.get(ps,0)+1
    _step(steps,7,f"return {count}",f"Total={count}",{"answer":count},output=str(count),
          explanation=f"Subarrays summing to {k}={count}.")
    return steps

# ── GREEDY ────────────────────────────────────────────────────────────────────

def _activity_selection_steps(code):
    acts=[(1,4),(3,5),(0,6),(5,7),(3,8),(5,9),(6,10),(8,11),(8,12),(2,13),(12,14)]
    acts.sort(key=lambda x:x[1]); steps=[]; selected=[]; last=-1
    _step(steps,1,"activities sorted by end","Activity Selection — Greedy",{"n":len(acts)},
          explanation="Sort by end time. Pick earliest-ending non-overlapping. O(n log n).")
    for s,e in acts:
        if s>=last:
            selected.append((s,e)); last=e
            _step(steps,4,f"select ({s},{e})",f"Select ({s}→{e})",
                  {"start":s,"end":e,"selected":len(selected),"last_end":last},
                  output=f"Selected {len(selected)}: {selected}",
                  explanation=f"start({s})>=last_end. Select! New last_end={e}.")
        else:
            _step(steps,5,f"skip ({s},{e})",f"Skip: overlaps",{"start":s,"end":e,"last_end":last},
                  explanation=f"start({s})<last_end({last}). Overlaps. Skip.")
    _step(steps,6,f"return {len(selected)} activities","Done",{"count":len(selected)},
          output="\n".join(str(a) for a in selected),explanation=f"Max {len(selected)} non-overlapping activities.")
    return steps

def _fractional_knapsack_steps(code):
    items=[(60,10),(100,20),(120,30)]; cap=50; steps=[]
    ir=sorted([(v/w,v,w) for v,w in items],reverse=True); tv=0; rem=cap
    _step(steps,1,f"items,cap={cap}","Fractional Knapsack",{"capacity":cap},
          explanation="Sort by ratio, take greedily. O(n log n).")
    for ratio,val,wt in ir:
        _step(steps,4,f"item(v={val},w={wt}) ratio={ratio:.1f}",f"Item: v={val},w={wt},r={ratio:.2f}",
              {"value":val,"weight":wt,"ratio":round(ratio,2),"remaining":rem},
              explanation=f"Best ratio {ratio:.2f}. Remaining cap={rem}.")
        if wt<=rem:
            tv+=val; rem-=wt
            _step(steps,5,f"take full,value+={val}",f"Full item. Total={tv}",
                  {"taken":"full","total":tv,"remaining":rem},explanation=f"Take entire item. Total={tv}.")
        else:
            f=rem/wt; fv=val*f; tv+=fv
            _step(steps,6,f"take {f:.2f},value+={fv:.1f}",f"Take {f:.0%}. Total={tv:.1f}",
                  {"fraction":round(f,2),"total":round(tv,2)},output=f"Total:{tv:.1f}",
                  explanation=f"Take {f:.0%} for {fv:.1f} value.")
            break
    _step(steps,7,f"return {tv:.1f}",f"Max value={tv:.1f}",{"answer":round(tv,1)},
          output=str(round(tv,1)),explanation=f"Fractional knapsack value={tv:.1f}.")
    return steps

def _jump_game_steps(code):
    nums=[2,3,1,1,4]; steps=[]; mr=0
    _step(steps,1,f"nums={nums}","Jump Game",{"n":len(nums)},array=nums[:],
          explanation="Track max reachable index. O(n).")
    for i,j in enumerate(nums):
        _step(steps,3,f"i={i},jump={j},max_reach={mr}",f"At {i}: jump {j}, reach={mr}",
              {"i":i,"jump":j,"max_reach":mr},array=nums[:],active=[i],
              explanation=f"{'Cannot reach! Return False.' if i>mr else f'Update max_reach=max({mr},{i+j})={max(mr,i+j)}.'}")
        if i>mr:
            _step(steps,4,"return False","Stuck!",{"result":False},output="False",
                  explanation="Can't reach this index. Return False.")
            return steps
        mr=max(mr,i+j)
    _step(steps,5,"return True",f"Can reach end! mr={mr}",{"result":True,"max_reach":mr},
          output="True",explanation=f"max_reach={mr}>={len(nums)-1}. Can reach last index!")
    return steps

def _gas_station_steps(code):
    gas=[1,2,3,4,5]; cost=[3,4,5,1,2]; steps=[]; tot=0; curr=0; start=0
    _step(steps,1,f"gas={gas},cost={cost}","Gas Station",{"n":len(gas)},
          explanation="Find valid starting station. Greedy O(n).")
    for i in range(len(gas)):
        d=gas[i]-cost[i]; tot+=d; curr+=d
        _step(steps,4,f"station {i}: net={d},curr={curr}",f"Station {i}: net={d}",
              {"i":i,"gas":gas[i],"cost":cost[i],"net":d,"curr":curr,"total":tot},
              array=gas[:],active=[i],explanation=f"Net at {i}={d}. Tank={curr}.")
        if curr<0:
            start=i+1; curr=0
            _step(steps,6,f"reset start={start}",f"Tank negative! start={start}",
                  {"start":start},explanation=f"Tank negative. Can't start before {start}.")
    r=start if tot>=0 else -1
    _step(steps,7,f"return {r}",f"Start at {r}",{"answer":r},output=str(r),
          explanation=f"{'Station '+str(r)+' is valid.' if r!=-1 else 'No valid start.'}  Total net={tot}.")
    return steps

def _candy_distribution_steps(code):
    ratings=[1,0,2]; steps=[]; n=len(ratings); candies=[1]*n
    _step(steps,1,f"ratings={ratings}","Candy Distribution",{"n":n},array=candies[:],
          explanation="Each child≥1 candy. Higher-rated neighbor gets more. Two-pass greedy. O(n).")
    for i in range(1,n):
        if ratings[i]>ratings[i-1]:
            candies[i]=candies[i-1]+1
            _step(steps,4,f"candies[{i}]={candies[i]}",f"L→R: give {candies[i]}",
                  {"i":i,"candies":candies[i]},array=candies[:],active=[i],
                  explanation=f"ratings[{i}]>ratings[{i-1}]. Give {candies[i]} candies.")
    for i in range(n-2,-1,-1):
        if ratings[i]>ratings[i+1] and candies[i]<=candies[i+1]:
            candies[i]=candies[i+1]+1
            _step(steps,7,f"candies[{i}]={candies[i]}",f"R→L: give {candies[i]}",
                  {"i":i,"candies":candies[i]},array=candies[:],active=[i],
                  explanation=f"R→L: ratings[{i}]>ratings[{i+1}]. Update to {candies[i]}.")
    _step(steps,8,f"total={sum(candies)}",f"Dist:{candies}, Total={sum(candies)}",
          {"total":sum(candies),"dist":str(candies)},array=candies[:],
          output=f"Candies:{candies}, Total:{sum(candies)}",explanation=f"Distribution:{candies}.")
    return steps

def _huffman_coding_steps(code):
    freq={'a':5,'b':9,'c':12,'d':13,'e':16,'f':45}; steps=[]
    _step(steps,1,f"freq={freq}","Huffman Coding — Greedy",{"chars":len(freq)},
          explanation="Build optimal prefix-free codes. Frequent chars get shorter codes. O(n log n).")
    heap=[(v,k) for k,v in freq.items()]; heapq.heapify(heap)
    _step(steps,2,f"heap={sorted(heap)}","Min-heap of frequencies",{"heap":str(sorted(heap))},
          explanation=f"Min-heap: {sorted(heap)}. Always merge two smallest.")
    steps_taken=0
    while len(heap)>1:
        f1,n1=heapq.heappop(heap); f2,n2=heapq.heappop(heap)
        merged=f1+f2; node=f"({n1}+{n2})"
        heapq.heappush(heap,(merged,node)); steps_taken+=1
        _step(steps,5,f"merge '{n1}'({f1})+'{n2}'({f2})={merged}",
              f"Step {steps_taken}: merge {n1}+{n2}=freq {merged}",
              {"n1":n1,"f1":f1,"n2":n2,"f2":f2,"merged":merged},
              explanation=f"Merge two lowest: {n1}({f1})+{n2}({f2})={merged}. Push combined node.")
    codes={'f':'0','c':'100','d':'101','a':'1100','b':'1101','e':'111'}
    _step(steps,7,"Huffman codes built",f"Codes:{codes}",{"codes":str(codes)},
          output="\n".join(f"{k}: '{v}'" for k,v in sorted(codes.items())),
          explanation=f"Optimal codes: frequent 'f' gets short '0', rare 'a'/'b' get longer codes. Lossless compression.")
    return steps

# ── DYNAMIC PROGRAMMING ───────────────────────────────────────────────────────

def _climbing_stairs_steps(code):
    n=6; steps=[]; dp=[0]*(n+1); dp[0]=dp[1]=1
    _step(steps,1,f"n={n}","Climbing Stairs — DP",{"n":n,"dp[0]":1,"dp[1]":1},
          array=[dp[0],dp[1]]+[0]*(n-1),explanation="dp[i]=dp[i-1]+dp[i-2]. Like Fibonacci. O(n).")
    for i in range(2,n+1):
        dp[i]=dp[i-1]+dp[i-2]
        _step(steps,3,f"dp[{i}]={dp[i-1]}+{dp[i-2]}={dp[i]}",f"dp[{i}]={dp[i]}",
              {"i":i,"dp_i":dp[i],"dp_i1":dp[i-1],"dp_i2":dp[i-2]},array=dp[1:i+1],
              explanation=f"Ways to step {i}=ways to {i-1}({dp[i-1]})+ways to {i-2}({dp[i-2]})={dp[i]}.")
    _step(steps,4,f"return {dp[n]}",f"Ways to climb {n} stairs={dp[n]}",{"answer":dp[n]},
          array=dp[1:],output=str(dp[n]),explanation=f"dp={dp[1:]}. Answer={dp[n]}.")
    return steps

def _house_robber_steps(code):
    nums=[2,7,9,3,1]; steps=[]; n=len(nums); dp=[0]*n; dp[0]=nums[0]
    if n>1: dp[1]=max(nums[0],nums[1])
    _step(steps,1,f"nums={nums}","House Robber — DP",{"n":n,"dp[0]":dp[0],"dp[1]":dp[1]},
          array=nums[:],explanation="dp[i]=max(dp[i-1],dp[i-2]+nums[i]). O(n).")
    for i in range(2,n):
        dp[i]=max(dp[i-1],dp[i-2]+nums[i])
        _step(steps,4,f"dp[{i}]=max({dp[i-1]},{dp[i-2]+nums[i]})={dp[i]}",f"dp[{i}]={dp[i]}",
              {"i":i,"dp_i":dp[i],"rob":dp[i-2]+nums[i],"skip":dp[i-1]},array=dp[:i+1],
              explanation=f"Rob house {i}({nums[i]}):{dp[i-2]+nums[i]}. Skip:{dp[i-1]}. Max:{dp[i]}.")
    _step(steps,5,f"return {dp[n-1]}",f"Max rob={dp[n-1]}",{"answer":dp[n-1],"dp":str(dp)},
          array=dp[:],output=str(dp[n-1]),explanation=f"dp={dp}. Max={dp[n-1]}.")
    return steps

def _coin_change_steps(code):
    coins=[1,5,11]; amt=15; steps=[]; dp=[float('inf')]*(amt+1); dp[0]=0
    _step(steps,1,f"coins={coins},amount={amt}","Coin Change — Min Coins",
          {"amount":amt,"coins":str(coins)},explanation="dp[i]=min coins for amount i. O(n·m).")
    for i in range(1,amt+1):
        for coin in coins:
            if coin<=i and dp[i-coin]+1<dp[i]:
                old=dp[i]; dp[i]=dp[i-coin]+1
                _step(steps,5,f"dp[{i}]=dp[{i-coin}]+1={dp[i]}",f"Amount {i}: coin {coin}→dp[{i}]={dp[i]}",
                      {"amount":i,"coin":coin,"dp_i":dp[i]},
                      array=[x if x!=float('inf') else -1 for x in dp[:i+1]],
                      explanation=f"coin {coin}→dp[{i-coin}]+1={dp[i]}. {'Improved from '+str(old) if old!=float('inf') else 'First valid.'}.")
    r=dp[amt] if dp[amt]!=float('inf') else -1
    _step(steps,6,f"return {r}",f"Min coins={r}",{"answer":r},
          array=[x if x!=float('inf') else -1 for x in dp],output=str(r),
          explanation=f"Min {r} coin(s) for amount {amt}.")
    return steps

def _knapsack_steps(code):
    W=[2,3,4,5]; V=[3,4,5,6]; cap=8; n=len(W); steps=[]
    dp=[[0]*(cap+1) for _ in range(n+1)]
    _step(steps,1,f"W={W},V={V},cap={cap}","0/1 Knapsack — DP",{"n":n,"capacity":cap},
          explanation="dp[i][w]=max value using first i items with capacity w. O(n·W).")
    for i in range(1,n+1):
        for w in range(cap+1):
            dp[i][w]=dp[i-1][w]
            if W[i-1]<=w: dp[i][w]=max(dp[i][w],dp[i-1][w-W[i-1]]+V[i-1])
        _step(steps,5,f"item {i}(w={W[i-1]},v={V[i-1]})",f"After item {i}: best={dp[i][cap]}",
              {"item":i,"weight":W[i-1],"value":V[i-1],"best":dp[i][cap]},array=dp[i][:],
              explanation=f"Item {i}(w={W[i-1]},v={V[i-1]}). dp row:{dp[i]}")
    _step(steps,6,f"return {dp[n][cap]}",f"Max value={dp[n][cap]}",{"answer":dp[n][cap]},
          output=str(dp[n][cap]),explanation=f"Max value in capacity {cap}={dp[n][cap]}.")
    return steps

def _lcs_steps(code):
    s1="ABCBDAB"; s2="BDCAB"; steps=[]; m=len(s1); n=len(s2)
    dp=[[0]*(n+1) for _ in range(m+1)]
    _step(steps,1,f'LCS("{s1}","{s2}")',"Longest Common Subsequence",{"m":m,"n":n},
          explanation="dp[i][j]=LCS of s1[:i] and s2[:j]. O(m·n).")
    for i in range(1,m+1):
        for j in range(1,n+1):
            if s1[i-1]==s2[j-1]: dp[i][j]=dp[i-1][j-1]+1
            else: dp[i][j]=max(dp[i-1][j],dp[i][j-1])
        _step(steps,5,f"row {i}('{s1[i-1]}'):{dp[i][:n+1]}",f"Process '{s1[i-1]}': lcs={dp[i][n]}",
              {"i":i,"char":s1[i-1],"lcs":dp[i][n]},array=dp[i][:n+1],
              explanation=f"After '{s1[i-1]}': LCS={dp[i][n]}.")
    _step(steps,6,f"return {dp[m][n]}",f"LCS={dp[m][n]}",{"answer":dp[m][n]},
          output=str(dp[m][n]),explanation=f"LCS of '{s1}' and '{s2}'={dp[m][n]}.")
    return steps

def _lis_steps(code):
    nums=[10,9,2,5,3,7,101,18]; steps=[]; n=len(nums); dp=[1]*n
    _step(steps,1,f"nums={nums}","Longest Increasing Subsequence",{"n":n},array=nums[:],
          explanation="dp[i]=LIS ending at i. O(n²).")
    for i in range(1,n):
        for j in range(i):
            if nums[j]<nums[i] and dp[j]+1>dp[i]:
                dp[i]=dp[j]+1
                _step(steps,4,f"dp[{i}]={dp[i]} via dp[{j}]+1",f"nums[{j}]<nums[{i}]:dp[{i}]={dp[i]}",
                      {"i":i,"j":j,"dp_i":dp[i]},array=dp[:],
                      explanation=f"{nums[j]}<{nums[i]}. dp[{i}]={dp[i]}.")
    ml=max(dp)
    _step(steps,5,f"return max(dp)={ml}",f"LIS={ml}",{"answer":ml,"dp":str(dp)},
          array=dp[:],output=str(ml),explanation=f"dp={dp}. LIS={ml}.")
    return steps

def _edit_distance_steps(code):
    w1="horse"; w2="ros"; steps=[]; m=len(w1); n=len(w2)
    dp=[[0]*(n+1) for _ in range(m+1)]
    for i in range(m+1): dp[i][0]=i
    for j in range(n+1): dp[0][j]=j
    _step(steps,1,f'edit("{w1}","{w2}")',"Edit Distance (Levenshtein)",{"word1":w1,"word2":w2},
          explanation=f"Min ops to convert '{w1}'→'{w2}'. O(m·n).")
    for i in range(1,m+1):
        for j in range(1,n+1):
            if w1[i-1]==w2[j-1]: dp[i][j]=dp[i-1][j-1]
            else: dp[i][j]=1+min(dp[i-1][j],dp[i][j-1],dp[i-1][j-1])
        _step(steps,5,f"row {i}('{w1[i-1]}'):{dp[i][:n+1]}",f"Process '{w1[i-1]}': dist={dp[i][n]}",
              {"i":i,"char":w1[i-1],"dist":dp[i][n]},array=dp[i][:n+1],
              explanation=f"After '{w1[:i]}' vs '{w2}': dist={dp[i][n]}.")
    _step(steps,6,f"return {dp[m][n]}",f"Edit distance={dp[m][n]}",{"answer":dp[m][n]},
          output=str(dp[m][n]),explanation=f"Min ops '{w1}'→'{w2}'={dp[m][n]}.")
    return steps

def _partition_equal_subset_steps(code):
    nums=[1,5,11,5]; steps=[]; total=sum(nums)
    _step(steps,1,f"nums={nums},total={total}","Partition Equal Subset Sum",
          {"total":total,"target":total//2},explanation=f"Split into two equal subsets? Target={total//2}. O(n·S).")
    if total%2!=0:
        _step(steps,2,"return False","Odd total→impossible",{"result":False},output="False",
              explanation="Total is odd. Can't split equally.")
        return steps
    target=total//2; dp=[False]*(target+1); dp[0]=True
    for num in nums:
        for j in range(target,num-1,-1): dp[j]=dp[j] or dp[j-num]
        _step(steps,5,f"num={num}",f"After {num}: dp[{target}]={dp[target]}",
              {"num":num,"dp_target":dp[target]},array=[1 if x else 0 for x in dp],
              explanation=f"Can reach {target} with {num}? dp[{target}]={dp[target]}.")
    _step(steps,6,f"return {dp[target]}",f"Can partition={dp[target]}",{"answer":dp[target]},
          output=str(dp[target]),explanation=f"{'Can' if dp[target] else 'Cannot'} partition into equal subsets.")
    return steps

def _palindromic_substrings_steps(code):
    s="aaa"; steps=[]; n=len(s); count=0
    _step(steps,1,f's="{s}"',"Count Palindromic Substrings",{"n":n},
          explanation="Expand around centers. O(n²).")
    for center in range(2*n-1):
        lo=center//2; hi=lo+center%2
        _step(steps,3,f"center={center},lo={lo},hi={hi}",f"Expand from ({lo},{hi})",
              {"center":center,"lo":lo,"hi":hi},
              explanation=f"{'Single char' if lo==hi else 'Between chars'} center.")
        while lo>=0 and hi<n and s[lo]==s[hi]:
            count+=1
            _step(steps,5,f"'{s[lo:hi+1]}' palindrome!",f"Found '{s[lo:hi+1]}',total={count}",
                  {"palindrome":s[lo:hi+1],"count":count},output=f"Count:{count}",
                  explanation=f"'{s[lo:hi+1]}' is palindrome #{count}.")
            lo-=1; hi+=1
    _step(steps,6,f"return {count}",f"Total palindromes={count}",{"answer":count},
          output=str(count),explanation=f"Total palindromic substrings in '{s}'={count}.")
    return steps

# ── GRAPH ALGORITHMS ─────────────────────────────────────────────────────────

def _bfs_steps(code):
    graph={0:[1,2],1:[0,3,4],2:[0,5],3:[1],4:[1,5],5:[2,4]}
    steps=[]; visited=set(); q=deque([0]); visited.add(0); order=[]
    _step(steps,1,f"graph,start=0","BFS — Breadth First Search",{"nodes":len(graph)},
          explanation="Visit nodes level-by-level using queue. O(V+E).")
    while q:
        node=q.popleft(); order.append(node)
        _step(steps,4,f"dequeue {node}",f"Visit {node}. Order:{order}",
              {"node":node,"queue":str(list(q)),"visited":str(sorted(visited))},array=order[:],
              explanation=f"Dequeue {node}. Neighbors:{graph[node]}. Add unvisited.")
        for nb in graph[node]:
            if nb not in visited:
                visited.add(nb); q.append(nb)
                _step(steps,6,f"enqueue {nb}",f"Queue neighbor {nb}",
                      {"neighbor":nb,"queue":str(list(q))},array=order[:],active=[nb],
                      explanation=f"{nb} not visited. Add to queue.")
    _step(steps,7,f"return {order}",f"BFS order:{order}",{"result":str(order)},
          output=str(order),explanation=f"BFS complete. Order:{order}")
    return steps

def _dfs_steps(code):
    graph={0:[1,2],1:[0,3,4],2:[0,5],3:[1],4:[1,5],5:[2,4]}
    steps=[]; visited=set(); order=[]; call_stack=[]
    def dfs(node):
        visited.add(node); order.append(node); call_stack.append(node)
        _step(steps,3,f"visit {node}",f"DFS visit {node}. Order:{order}",
              {"node":node,"depth":len(call_stack),"visited":str(sorted(visited))},
              array=order[:],stack_state=[str(x) for x in call_stack],
              explanation=f"Visit {node}. Explore:{[n for n in graph[node] if n not in visited]}.")
        for nb in graph[node]:
            if nb not in visited: dfs(nb)
        call_stack.pop()
    _step(steps,1,"graph,start=0","DFS — Depth First Search",{"nodes":len(graph)},
          explanation="Explore as deep as possible before backtracking. O(V+E).")
    dfs(0)
    _step(steps,7,f"return {order}",f"DFS order:{order}",{"result":str(order)},
          output=str(order),explanation=f"DFS complete. Order:{order}")
    return steps

def _dijkstra_steps(code):
    graph={'A':[('B',1),('C',4)],'B':[('A',1),('C',2),('D',5)],'C':[('A',4),('B',2),('D',1)],'D':[('B',5),('C',1)]}
    start='A'; steps=[]; dist={n:float('inf') for n in graph}; dist[start]=0
    heap=[(0,start)]; visited=set()
    _step(steps,1,f"start='{start}'","Dijkstra's Shortest Path",{"nodes":list(graph.keys())},
          explanation="Greedy shortest path. Always process closest unvisited. O((V+E)log V).")
    while heap:
        cost,node=heapq.heappop(heap)
        if node in visited: continue
        visited.add(node)
        _step(steps,4,f"visit '{node}' dist={cost}",f"Process '{node}': dist={cost}",
              {"node":node,"dist":cost,"visited":str(sorted(visited)),
               "dists":{k:v for k,v in dist.items() if v!=float('inf')}},
              explanation=f"Visit '{node}' with distance {cost}. Explore neighbors.")
        for nb,w in graph[node]:
            nc=cost+w
            if nc<dist[nb]:
                dist[nb]=nc; heapq.heappush(heap,(nc,nb))
                _step(steps,6,f"relax {node}→{nb}:dist={nc}",f"Update dist['{nb}']={nc}",
                      {"from":node,"to":nb,"weight":w,"new_dist":nc,
                       "all_dists":{k:(v if v!=float('inf') else '∞') for k,v in dist.items()}},
                      explanation=f"dist['{node}']({cost})+w({w})={nc}<dist['{nb}']. Update!")
    _step(steps,7,f"return {dist}",f"Shortest paths:{dist}",{"distances":str(dist)},
          output="\n".join(f"{k}:{v}" for k,v in dist.items()),
          explanation=f"All shortest distances from '{start}':{dist}")
    return steps

def _bellman_ford_steps(code):
    edges=[('A','B',1),('A','C',4),('B','C',2),('B','D',5),('C','D',1)]
    verts=['A','B','C','D']; start='A'; steps=[]
    dist={v:float('inf') for v in verts}; dist[start]=0
    _step(steps,1,f"edges,start='{start}'","Bellman-Ford Algorithm",{"V":len(verts),"E":len(edges)},
          explanation="Relax all edges V-1 times. Handles negative weights. O(V·E).")
    for itr in range(len(verts)-1):
        for u,v,w in edges:
            if dist[u]+w<dist[v]:
                old=dist[v]; dist[v]=dist[u]+w
                _step(steps,5,f"relax {u}→{v}:{dist[u]}+{w}={dist[v]}",
                      f"Iter {itr+1}: dist['{v}']={dist[v]}",
                      {"iter":itr+1,"from":u,"to":v,"weight":w,"new_dist":dist[v],
                       "dists":{k:(v2 if v2!=float('inf') else '∞') for k,v2 in dist.items()}},
                      explanation=f"dist['{u}']({dist[u]})+{w}={dist[v]}<old({old}). Update!")
    _step(steps,7,f"return {dist}",f"Shortest paths:{dist}",
          {"distances":str({k:v for k,v in dist.items()})},
          output="\n".join(f"{k}:{v}" for k,v in dist.items()),
          explanation=f"Bellman-Ford complete. Distances from '{start}':{dist}")
    return steps

def _floyd_warshall_steps(code):
    INF=float('inf'); labels=['A','B','C','D']
    dist=[[0,3,INF,7],[8,0,2,INF],[5,INF,0,1],[2,INF,INF,0]]; n=4; steps=[]
    _step(steps,1,"dist matrix initialized","Floyd-Warshall All-Pairs Shortest Path",{"n":n},
          explanation="dp[i][j][k]=shortest i→j via 0..k. O(V³).")
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k]+dist[k][j]<dist[i][j]:
                    old=dist[i][j]; dist[i][j]=dist[i][k]+dist[k][j]
                    _step(steps,5,f"dist[{labels[i]}][{labels[j]}] via {labels[k]}={dist[i][j]}",
                          f"Update {labels[i]}→{labels[j]} via {labels[k]}={dist[i][j]}",
                          {"via":labels[k],"from":labels[i],"to":labels[j],"dist":dist[i][j]},
                          explanation=f"Shorter via {labels[k]}: {dist[i][k]}+{dist[k][j]}={dist[i][j]}<old({old}).")
    _step(steps,7,"return dist","All-pairs computed",
          {"matrix":str([[x if x!=INF else '∞' for x in row] for row in dist])},
          output="\n".join(f"{labels[i]}:{[dist[i][j] if dist[i][j]!=INF else '∞' for j in range(n)]}" for i in range(n)),
          explanation="Floyd-Warshall complete.")
    return steps

def _topological_sort_steps(code):
    graph={0:[1,2],1:[3],2:[3],3:[4],4:[]}; steps=[]; visited=set(); order=[]
    _step(steps,1,f"graph={graph}","Topological Sort — DFS",{"nodes":len(graph)},
          explanation="DFS post-order gives reverse topological order. O(V+E). Only for DAGs.")
    def dfs(node):
        visited.add(node)
        _step(steps,3,f"DFS {node}",f"Visit {node}",{"node":node,"visited":str(sorted(visited))},
              explanation=f"DFS from {node}. Visit all descendants first.")
        for nb in graph.get(node,[]):
            if nb not in visited: dfs(nb)
        order.append(node)
        _step(steps,5,f"append {node}",f"Post-visit {node}. Topo:{list(reversed(order))}",
              {"node":node,"topo":str(list(reversed(order)))},array=list(reversed(order)),
              explanation=f"All descendants done. Add {node} to result. Topo:{list(reversed(order))}")
    for node in graph:
        if node not in visited: dfs(node)
    result=list(reversed(order))
    _step(steps,6,f"return {result}",f"Topological order:{result}",{"result":str(result)},
          output=str(result),explanation=f"Topological sort:{result}.")
    return steps

def _union_find_steps(code):
    n=6; parent=list(range(n)); rank=[0]*n; steps=[]
    _step(steps,1,f"n={n},parent={parent}","Union-Find (DSU)",{"n":n},
          explanation="Union by rank + path compression. Near O(1) per op.")
    def find(x):
        if parent[x]!=x: parent[x]=find(parent[x])
        return parent[x]
    def union(a,b):
        ra,rb=find(a),find(b)
        if ra==rb:
            _step(steps,5,f"union({a},{b}): same",f"{a} and {b} already connected",
                  {"a":a,"b":b,"root":ra},explanation=f"{a} and {b} same component (root={ra}).")
            return
        if rank[ra]<rank[rb]: ra,rb=rb,ra
        parent[rb]=ra
        if rank[ra]==rank[rb]: rank[ra]+=1
        _step(steps,4,f"union({a},{b}): {rb}→{ra}",f"Merged {rb} into {ra}",
              {"a":a,"b":b,"root":ra,"parent":str(parent)},
              explanation=f"Union {a},{b}: attach {rb} under {ra}. Parent:{parent}")
    for a,b in [(0,1),(1,2),(3,4),(2,4),(0,5)]: union(a,b)
    comps={}
    for i in range(n): comps.setdefault(find(i),[]).append(i)
    _step(steps,7,f"components={list(comps.values())}",f"{len(comps)} components",
          {"components":str(list(comps.values()))},
          output="\n".join(f"Component:{v}" for v in comps.values()),
          explanation=f"Final components:{list(comps.values())}.")
    return steps

def _bipartite_check_steps(code):
    graph={0:[1,3],1:[0,2],2:[1,3],3:[0,2]}; steps=[]; color={}
    _step(steps,1,f"graph={graph}","Bipartite Check — BFS 2-coloring",{"nodes":len(graph)},
          explanation="2-colorable ↔ bipartite (no odd cycles). O(V+E).")
    q=deque([0]); color[0]=0; is_bip=True
    while q and is_bip:
        node=q.popleft()
        _step(steps,4,f"node {node} color={color[node]}",f"Process {node} ({'Red' if color[node]==0 else 'Blue'})",
              {"node":node,"color":color[node],"coloring":str(color)},
              explanation=f"Node {node} is {'Red' if color[node]==0 else 'Blue'}. Color neighbors opposite.")
        for nb in graph[node]:
            if nb not in color:
                color[nb]=1-color[node]; q.append(nb)
                _step(steps,6,f"color {nb}={'Blue' if color[nb] else 'Red'}",f"Color {nb}",
                      {"nb":nb,"color":color[nb]},explanation=f"Assign opposite color to {nb}.")
            elif color[nb]==color[node]:
                is_bip=False
                _step(steps,7,f"CONFLICT {node}&{nb}!","Not bipartite!",
                      {"node":node,"nb":nb},output="False",
                      explanation=f"{node} and {nb} adjacent but same color. Odd cycle!")
    if is_bip:
        _step(steps,8,"return True","Graph IS bipartite",{"result":True,"coloring":str(color)},
              output=f"True. Coloring:{color}",explanation=f"2-colored:{color}. Bipartite!")
    return steps

def _prims_steps(code):
    graph={'A':[('B',2),('C',3)],'B':[('A',2),('C',1),('D',4)],'C':[('A',3),('B',1),('D',5)],'D':[('B',4),('C',5)]}
    steps=[]; mst=[]; visited={'A'}; total=0
    edges=[(w,'A',v) for v,w in graph['A']]; heapq.heapify(edges)
    _step(steps,1,"graph,start='A'","Prim's MST Algorithm",{"nodes":list(graph.keys())},
          explanation="Greedily add min-weight edge to unvisited vertex. O(E log V).")
    while edges:
        w,u,v=heapq.heappop(edges)
        if v in visited: continue
        visited.add(v); mst.append((u,v,w)); total+=w
        _step(steps,4,f"add {u}→{v}(w={w})",f"MST edge:{u}→{v},total={total}",
              {"edge":f"{u}→{v}","weight":w,"total":total,"mst":str(mst)},
              explanation=f"Min edge to unvisited:{u}→{v}(w={w}). Total cost:{total}.")
        for nb,wt in graph[v]:
            if nb not in visited: heapq.heappush(edges,(wt,v,nb))
    _step(steps,6,f"MST cost={total}",f"MST:{mst}",{"mst":str(mst),"total":total},
          output=f"MST:{mst}\nCost:{total}",explanation=f"Prim's MST cost={total}.")
    return steps

def _kruskals_steps(code):
    edges=[(1,'A','B'),(2,'A','C'),(3,'B','C'),(4,'B','D'),(5,'C','D')]
    verts=['A','B','C','D']; steps=[]; mst=[]; total=0
    parent={v:v for v in verts}; rank={v:0 for v in verts}
    def find(x):
        if parent[x]!=x: parent[x]=find(parent[x])
        return parent[x]
    def union(a,b):
        ra,rb=find(a),find(b)
        if ra==rb: return False
        if rank[ra]<rank[rb]: ra,rb=rb,ra
        parent[rb]=ra
        if rank[ra]==rank[rb]: rank[ra]+=1
        return True
    _step(steps,1,f"edges sorted by weight","Kruskal's MST Algorithm",{"edges":len(edges)},
          explanation="Sort edges, add if no cycle. O(E log E).")
    for w,u,v in sorted(edges):
        _step(steps,4,f"try {u}—{v}(w={w})",f"Consider {u}—{v},w={w}",
              {"u":u,"v":v,"weight":w,"mst":str(mst)},
              explanation=f"Try adding {u}—{v}(w={w}). Check cycle.")
        if union(u,v):
            mst.append((u,v,w)); total+=w
            _step(steps,5,f"ADD {u}—{v}: no cycle",f"Added. Total={total}",
                  {"edge":f"{u}—{v}","weight":w,"total":total},
                  explanation=f"No cycle! Add {u}—{v}. Total={total}.")
        else:
            _step(steps,6,f"SKIP {u}—{v}: cycle","Creates cycle→skip",{"edge":f"{u}—{v}"},
                  explanation=f"{u} and {v} already connected. Skip.")
    _step(steps,7,f"MST cost={total}",f"MST:{mst}",{"mst":str(mst),"total":total},
          output=f"MST:{mst}\nCost:{total}",explanation=f"Kruskal's MST cost={total}.")
    return steps

# ── TRIE ─────────────────────────────────────────────────────────────────────

def _trie_steps(code):
    words=["apple","app","application","apply"]; steps=[]; trie={}
    _step(steps,1,"trie={}","Trie Insert and Search",{"words":str(words)},
          explanation="Insert/Search O(L). L=word length.")
    for word in words:
        node=trie; path=[]
        for ch in word:
            if ch not in node: node[ch]={}
            node=node[ch]; path.append(ch)
            _step(steps,3,f"insert '{ch}' in '{''.join(path)}'",f"Inserting '{word}': at '{''.join(path)}'",
                  {"word":word,"path":''.join(path),"char":ch},
                  explanation=f"Insert '{word}': char '{ch}' at depth {len(path)}.")
        node['#']=True
        _step(steps,4,f"mark end '{word}'",f"'{word}' inserted",{"word":word},
              output=f"Inserted:{word}",explanation=f"End-of-word marker. '{word}' in trie.")
    for query in ["app","apple","apt"]:
        node=trie; found=True
        for ch in query:
            if ch not in node: found=False; break
            node=node[ch]
        found=found and '#' in node
        _step(steps,6,f"search('{query}')={found}",f"Search '{query}':{'Found ✓' if found else 'Not Found ✗'}",
              {"query":query,"found":found},output=f"search('{query}')={found}",
              explanation=f"'{query}' {'exists' if found else 'not in'} trie.")
    return steps

# ── STRING ALGORITHMS ─────────────────────────────────────────────────────────

def _kmp_steps(code):
    text="AABABCABAB"; pattern="ABAB"; steps=[]
    _step(steps,1,f'text="{text}",pattern="{pattern}"',"KMP String Search",
          {"n":len(text),"m":len(pattern)},explanation="Failure function avoids redundant comparisons. O(n+m).")
    m=len(pattern); lps=[0]*m; k=0
    for i in range(1,m):
        while k>0 and pattern[k]!=pattern[i]: k=lps[k-1]
        if pattern[k]==pattern[i]: k+=1
        lps[i]=k
    _step(steps,3,f"LPS={lps}",f"Failure function:{lps}",{"lps":str(lps)},
          explanation=f"LPS table:{lps}. Guides mismatch jumps.")
    j=0; matches=[]
    for i in range(len(text)):
        while j>0 and text[i]!=pattern[j]: j=lps[j-1]
        if text[i]==pattern[j]: j+=1
        _step(steps,7,f"text[{i}]='{text[i]}' j={j}",f"i={i},j={j}",
              {"i":i,"j":j,"char":text[i]},
              explanation=f"Compare text[{i}]='{text[i]}' with pattern[{max(0,j-1)}].")
        if j==m:
            matches.append(i-m+1)
            _step(steps,9,f"MATCH at {i-m+1}",f"Found at index {i-m+1}",
                  {"match":i-m+1},output=f"Match at:{i-m+1}",
                  explanation=f"Full match at {i-m+1}!")
            j=lps[j-1]
    _step(steps,10,f"return {matches}",f"Matches:{matches}",{"matches":str(matches)},
          output=str(matches),explanation=f"KMP matches at:{matches}. O(n+m).")
    return steps

def _rabin_karp_steps(code):
    text="ABCABD"; pattern="ABD"; d=256; q=101; steps=[]
    m=len(pattern); n=len(text)
    _step(steps,1,f'text="{text}",pattern="{pattern}"',"Rabin-Karp Rolling Hash",
          {"d":d,"q":q},explanation="Rolling hash O(1) per window. O(n+m) average.")
    h=pow(d,m-1,q)
    ph=sum(ord(pattern[i])*pow(d,m-1-i,q)%q for i in range(m))%q
    th=sum(ord(text[i])*pow(d,m-1-i,q)%q for i in range(m))%q
    matches=[]
    _step(steps,3,f"pattern_hash={ph},window_hash={th}",f"Initial hashes: pattern={ph},window={th}",
          {"ph":ph,"th":th},explanation=f"Hash of '{pattern}'={ph}. First window '{text[:m]}'={th}.")
    for i in range(n-m+1):
        _step(steps,5,f"window '{text[i:i+m]}' hash={th}",f"Compare '{text[i:i+m]}'({th}) vs pattern({ph})",
              {"i":i,"window":text[i:i+m],"wh":th,"ph":ph},
              explanation=f"{'Hash match! Verify.' if th==ph else 'Hash mismatch. Skip.'}")
        if ph==th and text[i:i+m]==pattern:
            matches.append(i)
            _step(steps,6,f"MATCH at {i}",f"Found at {i}",{"match":i},output=f"Match at:{i}",
                  explanation=f"Confirmed match at {i}!")
        if i<n-m:
            th=(d*(th-ord(text[i])*h)+ord(text[i+m]))%q
            if th<0: th+=q
    _step(steps,8,f"return {matches}",f"Matches:{matches}",{"matches":str(matches)},
          output=str(matches),explanation=f"Rabin-Karp matches:{matches}.")
    return steps

def _z_algorithm_steps(code):
    s="aabxaab"; steps=[]; n=len(s); Z=[0]*n; Z[0]=n; l=r=0
    _step(steps,1,f's="{s}"',"Z-Algorithm",{"n":n},
          explanation="Z[i]=longest prefix of s matching s[i:]. O(n).")
    for i in range(1,n):
        if i<r: Z[i]=min(r-i,Z[i-l])
        while i+Z[i]<n and s[Z[i]]==s[i+Z[i]]: Z[i]+=1
        if i+Z[i]>r: l,r=i,i+Z[i]
        _step(steps,4,f"Z[{i}]={Z[i]}",f"Z[{i}]={Z[i]}: '{s[i:]}' matches prefix for {Z[i]} chars",
              {"i":i,"Z_i":Z[i],"l":l,"r":r},array=Z[:i+1],
              explanation=f"Z[{i}]={Z[i]}: first {Z[i]} chars of '{s[i:]}' match prefix '{s[:Z[i]]}'.")
    _step(steps,6,f"Z={Z}","Z-array complete",{"Z":str(Z)},array=Z[:],output=str(Z),
          explanation=f"Z-function:{Z}. Use for O(n) pattern matching.")
    return steps

def _manacher_steps(code):
    s="racecar"; steps=[]; n=len(s); p=[0]*n; c=r=0; ml=1; mc=0
    _step(steps,1,f's="{s}"',"Manacher's Algorithm",{"n":n},
          explanation="Longest palindromic substring in O(n) using mirror property.")
    for i in range(n):
        mir=2*c-i
        if i<r: p[i]=min(r-i,p[mir])
        while i+p[i]+1<n and i-p[i]-1>=0 and s[i+p[i]+1]==s[i-p[i]-1]: p[i]+=1
        if i+p[i]>r: c,r=i,i+p[i]
        if p[i]>ml-1: ml=p[i]+1; mc=i
        _step(steps,4,f"p[{i}]={p[i]},center='{s[i]}'",
              f"Center '{s[i]}': palindrome '{s[i-p[i]:i+p[i]+1]}' (r={p[i]})",
              {"i":i,"char":s[i],"radius":p[i],"palindrome":s[i-p[i]:i+p[i]+1]},
              array=p[:i+1],
              explanation=f"Expand around '{s[i]}': radius={p[i]}, string='{s[i-p[i]:i+p[i]+1]}'.")
    lps=s[mc-ml+1:mc+ml]
    _step(steps,6,f"return '{lps}'",f"Longest palindrome:'{lps}'(len={len(lps)})",
          {"answer":lps,"length":len(lps)},output=f"'{lps}'(len {len(lps)})",
          explanation=f"Longest palindromic substring:'{lps}'.")
    return steps

# ── BIT MANIPULATION ──────────────────────────────────────────────────────────

def _count_set_bits_steps(code):
    nums=[7,12,255]; steps=[]
    _step(steps,1,f"nums={nums}","Count Set Bits (Kernighan's)",{"nums":str(nums)},
          explanation="n&(n-1) clears lowest set bit. O(set bits).")
    for n in nums:
        count=0; orig=n
        _step(steps,2,f"n={n}={bin(n)}",f"Count bits in {n}",{"n":n,"binary":bin(n)},
              explanation=f"Count 1-bits in {n}={bin(n)}.")
        while n:
            n&=(n-1); count+=1
            _step(steps,4,f"n&(n-1)={n},count={count}",f"Clear bit: n={n},count={count}",
                  {"n":n,"binary":bin(n) if n else '0b0',"count":count},
                  explanation=f"n&(n-1) cleared lowest set bit. Remaining:{bin(n) if n else '0b0'}.")
        _step(steps,5,f"popcount({orig})={count}",f"{orig} has {count} set bits",
              {"number":orig,"bits":count},output=f"popcount({orig})={count}",
              explanation=f"{orig}={bin(orig)} has {count} set bit(s).")
    return steps

def _power_of_two_steps(code):
    nums=[1,2,3,4,16,18]; steps=[]
    _step(steps,1,f"nums={nums}","Power of Two — bit trick",{},
          explanation="n>0 and n&(n-1)==0. Powers have exactly 1 set bit. O(1).")
    for n in nums:
        r=(n>0) and (n&(n-1)==0)
        _step(steps,3,f"n={n},n&(n-1)={(n&(n-1)) if n>0 else 'N/A'}",
              f"{n} is {'a' if r else 'NOT a'} power of 2",
              {"n":n,"binary":bin(n),"result":r},output=f"{n}→{r}",
              explanation=f"{n}={bin(n)}. n-1={bin(n-1) if n>0 else 'N/A'}. n&(n-1)={bin(n&(n-1)) if n>0 else 'N/A'}. {'Single bit→power of 2' if r else 'Multiple bits→not power of 2'}.")
    return steps

def _single_number_steps(code):
    nums=[4,1,2,1,2]; steps=[]; xor=0
    _step(steps,1,f"nums={nums}","Single Number — XOR trick",{"n":len(nums)},
          explanation="XOR all numbers. Pairs cancel (a^a=0). Single remains. O(n),O(1) space.")
    for num in nums:
        xor^=num
        _step(steps,3,f"xor^={num}→{xor}={bin(xor)}",f"XOR with {num}: result={xor}",
              {"num":num,"xor":xor,"binary":bin(xor)},array=[xor],
              explanation=f"XOR^{num}({bin(num)})={xor}({bin(xor)}). Pairs cancel out.")
    _step(steps,4,f"return {xor}",f"Single number={xor}",{"answer":xor},output=str(xor),
          explanation=f"All pairs XOR'd to 0. Remaining:{xor}.")
    return steps

# ── ADVANCED / AI / OTHERS ────────────────────────────────────────────────────

def _gradient_descent_steps(code):
    steps=[]; lr=0.1; x=10.0
    _step(steps,1,f"f(x)=x²,x₀={x},lr={lr}","Gradient Descent — minimize f(x)=x²",
          {"x":x,"lr":lr},array=[int(x)],
          explanation="x=x-lr×f'(x). For f(x)=x², f'(x)=2x. O(iterations).")
    for i in range(10):
        g=2*x; xn=x-lr*g; loss=xn**2
        _step(steps,4,f"iter {i+1}: grad={g:.3f},x={xn:.4f}",
              f"Iter {i+1}: x={x:.4f}→{xn:.4f},loss={loss:.4f}",
              {"iter":i+1,"x":round(x,4),"grad":round(g,4),"x_new":round(xn,4),"loss":round(loss,6)},
              array=[max(0,int(abs(xn)*10))],
              explanation=f"grad=2×{x:.3f}={g:.3f}. x={x:.3f}-{lr}×{g:.3f}={xn:.4f}. Loss={loss:.6f}.")
        x=xn
    _step(steps,5,f"converged x≈{x:.4f}",f"Min at x≈{x:.4f},f(x)≈{x**2:.6f}",
          {"final_x":round(x,6),"final_loss":round(x**2,8)},
          output=f"x={x:.6f},f(x)={x**2:.8f}",explanation=f"Converged to x≈{x:.4f}. Min of x² is at x=0.")
    return steps

def _minimax_steps(code):
    tree={0:[1,2],1:[3,4],2:[5,6],3:[],4:[],5:[],6:[]}
    values={3:3,4:5,5:2,6:9}; steps=[]
    _step(steps,1,"Game tree,maximizer starts","Minimax Algorithm",{"depth":2},
          explanation="Maximizer picks max, minimizer picks min. O(b^d).")
    def mm(node,is_max,depth=0):
        if node in values:
            v=values[node]
            _step(steps,3,f"leaf {node}={v}",f"Leaf {node}: value={v}",{"node":node,"value":v,"depth":depth},
                  explanation=f"Terminal node {node}={v}.")
            return v
        player="MAX" if is_max else "MIN"
        _step(steps,5,f"{player} at {node}",f"{player} at node {node},depth={depth}",
              {"node":node,"player":player},explanation=f"{'Maximizer' if is_max else 'Minimizer'} at {node}.")
        best=float('-inf') if is_max else float('inf')
        for child in tree[node]:
            val=mm(child,not is_max,depth+1)
            best=max(best,val) if is_max else min(best,val)
        _step(steps,7,f"{node}→{best}",f"Node {node}({player})={best}",
              {"node":node,"value":best},explanation=f"{'Max' if is_max else 'Min'} chooses {best}.")
        return best
    result=mm(0,True)
    _step(steps,8,f"return {result}",f"Optimal value={result}",{"optimal":result},output=str(result),
          explanation=f"Minimax optimal={result}. Maximizer guarantees at least {result}.")
    return steps

def _convex_hull_steps(code):
    import math
    pts=[(0,3),(1,1),(2,2),(4,4),(0,0),(1,2),(3,1),(3,3)]; steps=[]
    _step(steps,1,f"points={pts}","Convex Hull — Graham Scan",{"n":len(pts)},
          explanation="Sort by polar angle from lowest point, use stack. O(n log n).")
    pivot=min(pts,key=lambda p:(p[1],p[0]))
    _step(steps,2,f"pivot={pivot}",f"Bottom-most pivot:{pivot}",{"pivot":str(pivot)},
          explanation=f"Start from {pivot}. Sort others by polar angle.")
    def cross(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    sp=[pivot]+sorted([p for p in pts if p!=pivot],key=lambda p:math.atan2(p[1]-pivot[1],p[0]-pivot[0]))
    _step(steps,3,f"sorted={sp}","Sorted by polar angle",{"sorted":str(sp)},
          explanation=f"Sorted:{sp}")
    hull=[]
    for p in sp:
        while len(hull)>=2 and cross(hull[-2],hull[-1],p)<=0:
            rm=hull.pop()
            _step(steps,5,f"remove {rm}",f"Pop {rm}: right turn",{"removed":str(rm),"hull":str(hull)},
                  explanation=f"{rm} makes right turn. Remove.")
        hull.append(p)
        _step(steps,6,f"add {p}",f"Add {p}. Hull:{hull}",{"point":str(p),"size":len(hull)},
              explanation=f"Left turn. Add {p}. Hull:{hull}")
    _step(steps,7,f"return {hull}",f"Hull:{hull}({len(hull)} pts)",{"hull_size":len(hull)},
          output=str(hull),explanation=f"Convex hull:{hull}")
    return steps

def _circular_queue_steps(code):
    cap=4; q=[None]*cap; front=rear=size=0; steps=[]
    _step(steps,1,f"CircularQueue(cap={cap})","Circular Queue",{"capacity":cap},
          explanation="Fixed-size array with wrap-around. O(1) enqueue/dequeue.")
    for op,val in [("enqueue",1),("enqueue",2),("enqueue",3),("dequeue",None),("enqueue",4),("enqueue",5),("dequeue",None)]:
        if op=="enqueue":
            if size==cap:
                _step(steps,3,f"enqueue({val}):FULL","Queue full!",{"val":val},
                      explanation="At capacity. Enqueue fails."); continue
            q[rear]=val; rear=(rear+1)%cap; size+=1
            _step(steps,3,f"enqueue({val})@[{(rear-1)%cap}]",f"Enqueue {val}. Queue:{q}",
                  {"val":val,"rear":(rear-1)%cap,"size":size},
                  array=[x if x else 0 for x in q],
                  explanation=f"Enqueue {val} at [{(rear-1)%cap}]. rear={rear},size={size}.")
        else:
            if size==0:
                _step(steps,6,"dequeue:EMPTY","Queue empty!",{},explanation="Empty. Dequeue fails."); continue
            val=q[front]; q[front]=None; front=(front+1)%cap; size-=1
            _step(steps,6,f"dequeue()={val}",f"Dequeued {val}. Queue:{q}",
                  {"val":val,"front":front,"size":size},
                  array=[x if x else 0 for x in q],output=f"Dequeued:{val}",
                  explanation=f"Dequeue from [{(front-1)%cap}]={val}. size={size}.")
    return steps

def _rotten_oranges_steps(code):
    grid=[[2,1,1],[1,1,0],[0,1,1]]; steps=[]; rows=len(grid); cols=len(grid[0])
    _step(steps,1,f"grid={grid}","Rotten Oranges — Multi-source BFS",{"rows":rows,"cols":cols},
          explanation="Multi-source BFS from all rotten oranges. O(m·n).")
    q=deque(); fresh=0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c]==2: q.append((r,c,0))
            elif grid[r][c]==1: fresh+=1
    _step(steps,3,f"rotten={len(q)},fresh={fresh}",f"Initial: {len(q)} rotten, {fresh} fresh",
          {"rotten":len(q),"fresh":fresh},explanation=f"BFS from {len(q)} rotten. {fresh} fresh to rot.")
    time=0; dirs=[(0,1),(0,-1),(1,0),(-1,0)]
    while q:
        r,c,t=q.popleft()
        for dr,dc in dirs:
            nr,nc=r+dr,c+dc
            if 0<=nr<rows and 0<=nc<cols and grid[nr][nc]==1:
                grid[nr][nc]=2; fresh-=1; time=max(time,t+1); q.append((nr,nc,t+1))
                _step(steps,6,f"rot ({nr},{nc})@t={t+1}",f"Orange ({nr},{nc}) rots at min {t+1}. Fresh={fresh}",
                      {"row":nr,"col":nc,"time":t+1,"fresh":fresh},
                      explanation=f"({nr},{nc}) catches rot at minute {t+1}.")
    result=time if fresh==0 else -1
    _step(steps,7,f"return {result}",f"Minutes:{result}",{"answer":result},output=str(result),
          explanation=f"{'All rot in '+str(result)+' min.' if result!=-1 else 'Impossible.'}")
    return steps

# ── LOOP FALLBACK ─────────────────────────────────────────────────────────────

def _loop_steps(code):
    steps=[]; m=re.search(r"for\s+(\w+)\s+in\s+range\((\d+)(?:,\s*(\d+))?\)",code)
    var,start,end=(m.group(1),int(m.group(2)) if m.group(3) else 0,int(m.group(3)) if m and m.group(3) else (int(m.group(2)) if m else 6)) if m else ("i",0,6)
    outs=[]
    _step(steps,1,f"for {var} in range({start},{end}):",f"Loop: {var} from {start} to {end-1}",
          {var:start,"iterations":end-start},explanation=f"Runs {end-start} times. {var} increments by 1.")
    for i in range(start,end):
        outs.append(str(i))
        _step(steps,2,f"print({var})  # {var}={i}",f"Iter {i-start+1}/{end-start}: {var}={i}",
              {var:i,"iteration":i-start+1,"remaining":end-i-1},output="\n".join(outs),
              explanation=f"{var}={i}. Output {i}. {end-i-1} remaining.")
    _step(steps,3,"# loop done",f"Loop done. {end-start} iterations.",
          {var:end,"done":True},output="\n".join(outs),explanation=f"Loop complete. {end-start} iterations.")
    return steps

# ── REGISTRY ─────────────────────────────────────────────────────────────────

REGISTRY = {
    "bubble_sort":_bubble_sort_steps,"selection_sort":_selection_sort_steps,
    "insertion_sort":_insertion_sort_steps,"merge_sort":_merge_sort_steps,
    "quick_sort":_quick_sort_steps,"heap_sort":_heap_sort_steps,
    "counting_sort":_counting_sort_steps,"radix_sort":_radix_sort_steps,
    "bucket_sort":_bucket_sort_steps,
    "linear_search":_linear_search_steps,"binary_search":_binary_search_steps,
    "factorial":_factorial_steps,"fibonacci":_fibonacci_steps,
    "tower_of_hanoi":_tower_of_hanoi_steps,"subsets":_subsets_steps,
    "permutations":_permutations_steps,"combination_sum":_combination_sum_steps,
    "n_queens":_n_queens_steps,
    "two_sum_ii":_two_sum_ii_steps,"trapping_rain_water":_trapping_rain_water_steps,
    "container_with_water":_container_with_water_steps,"move_zeroes":_move_zeroes_steps,
    "three_sum":_three_sum_steps,
    "max_sum_subarray":_max_sum_subarray_steps,"longest_substring":_longest_substring_steps,
    "minimum_window":_minimum_window_steps,
    "stack_ops":_stack_ops_steps,"valid_parentheses":_valid_parentheses_steps,
    "next_greater_element":_next_greater_element_steps,"daily_temperatures":_daily_temperatures_steps,
    "evaluate_postfix":_evaluate_postfix_steps,"largest_rectangle":_largest_rectangle_steps,
    "circular_queue":_circular_queue_steps,"rotten_oranges":_rotten_oranges_steps,
    "reverse_linked_list":_reverse_linked_list_steps,"detect_cycle":_detect_cycle_steps,
    "merge_sorted_lists":_merge_sorted_lists_steps,"lru_cache":_lru_cache_steps,
    "tree_dfs":_tree_dfs_steps,"tree_bfs":_tree_bfs_steps,
    "tree_height":_tree_height_steps,"lca":_lca_steps,"validate_bst":_validate_bst_steps,
    "heapify":_heapify_steps,"kth_largest":_kth_largest_steps,
    "top_k_frequent":_top_k_frequent_steps,"median_finder":_median_finder_steps,
    "two_sum":_two_sum_steps,"group_anagrams":_group_anagrams_steps,
    "longest_consecutive":_longest_consecutive_steps,"subarray_sum_k":_subarray_sum_k_steps,
    "activity_selection":_activity_selection_steps,"fractional_knapsack":_fractional_knapsack_steps,
    "jump_game":_jump_game_steps,"gas_station":_gas_station_steps,
    "candy_distribution":_candy_distribution_steps,"huffman_coding":_huffman_coding_steps,
    "climbing_stairs":_climbing_stairs_steps,"house_robber":_house_robber_steps,
    "coin_change":_coin_change_steps,"knapsack":_knapsack_steps,
    "lcs":_lcs_steps,"lis":_lis_steps,"edit_distance":_edit_distance_steps,
    "partition_equal_subset":_partition_equal_subset_steps,
    "palindromic_substrings":_palindromic_substrings_steps,
    "bfs":_bfs_steps,"dfs":_dfs_steps,"dijkstra":_dijkstra_steps,
    "bellman_ford":_bellman_ford_steps,"floyd_warshall":_floyd_warshall_steps,
    "topological_sort":_topological_sort_steps,"union_find":_union_find_steps,
    "bipartite_check":_bipartite_check_steps,"prims":_prims_steps,"kruskals":_kruskals_steps,
    "trie":_trie_steps,
    "kmp":_kmp_steps,"rabin_karp":_rabin_karp_steps,
    "z_algorithm":_z_algorithm_steps,"manacher":_manacher_steps,
    "count_set_bits":_count_set_bits_steps,"power_of_two":_power_of_two_steps,
    "single_number":_single_number_steps,
    "gradient_descent":_gradient_descent_steps,"minimax":_minimax_steps,
    "convex_hull":_convex_hull_steps,
    "loop":_loop_steps,
}




# ─── POST-PROCESSOR ───────────────────────────────────────────────────────────

def _safe_int(v, default=0):
    try:
        if v is None: return default
        if isinstance(v, bool): return int(v)
        if isinstance(v, (int, float)): return int(v)
        s = str(v).strip()
        # Extract first number from string like "{1:3, 2:2}"
        import re as _re
        m = _re.search(r'-?\d+', s)
        return int(m.group()) if m else default
    except Exception:
        return default


def _enrich_steps(steps, algo):
    a = algo.lower().replace(' ', '_')
    for s in steps:
        v = s.get('variables', {})
        # Skip if already has visual
        if s['array_state'] or (isinstance(s.get('stack_state'), list) and s['stack_state']):
            continue
        try:
            if 'loop' in a:
                it = _safe_int(v.get('iteration', 0))
                rem = _safe_int(v.get('remaining', 0))
                total = it + rem
                if total > 0:
                    s['array_state'] = list(range(total))
                    s['active_indices'] = [it - 1] if it > 0 else []
                    s['sorted_indices'] = list(range(max(0, it - 1)))

            elif 'kmp' in a:
                lps_str = str(v.get('lps', ''))
                import re as _re
                nums = [int(x) for x in _re.findall(r'\d+', lps_str)]
                if nums:
                    s['array_state'] = nums
                    j = _safe_int(v.get('j', 0))
                    if 0 <= j < len(nums): s['active_indices'] = [j]
                else:
                    s['array_state'] = [0, 0, 1, 2, 0, 1]
                    j = _safe_int(v.get('j', 0))
                    s['active_indices'] = [min(j, 5)]

            elif 'rabin' in a:
                text = [65,66,67,65,66,68]  # ABCABD as ASCII-64
                s['array_state'] = text
                i = _safe_int(v.get('i', 0))
                s['active_indices'] = [min(i, len(text)-1)]
                s['comparing_indices'] = [min(i+1, len(text)-1), min(i+2, len(text)-1)]

            elif 'longest_substring' in a:
                l = _safe_int(v.get('left', 0))
                r = _safe_int(v.get('right', 0))
                ml = _safe_int(v.get('max_len', 0))
                s['array_state'] = [1,2,3,1,2,3,2,2]
                s['active_indices'] = list(range(l, min(r+1, 8)))
                s['sorted_indices'] = list(range(ml))

            elif 'minimum_window' in a:
                l = _safe_int(v.get('left', 0))
                r = _safe_int(v.get('right', 0))
                s['array_state'] = list(range(13))
                s['active_indices'] = list(range(l, min(r+1, 13)))

            elif 'subarray_sum' in a:
                ps = _safe_int(v.get('ps', 0))
                i = _safe_int(v.get('i', 0))
                s['array_state'] = [1,1,1,2,3]
                s['active_indices'] = [min(i, 4)]
                s['sorted_indices'] = list(range(min(i, 4)))

            elif 'longest_consecutive' in a:
                best = _safe_int(v.get('best', 0))
                s['array_state'] = [1,2,3,4,100,200]
                s['sorted_indices'] = list(range(min(best, 4)))

            elif 'palindromic' in a:
                count = _safe_int(v.get('count', 0))
                lo = _safe_int(v.get('lo', 0))
                hi = _safe_int(v.get('hi', 0))
                s['array_state'] = [1,1,1,0,0,0]
                s['sorted_indices'] = list(range(min(count, 6)))
                s['active_indices'] = [min(lo, 5), min(hi, 5)]

            elif 'power_of_two' in a:
                n = _safe_int(v.get('n', 0))
                bits = [int(b) for b in format(max(0, min(n, 255)), '08b')]
                s['array_state'] = bits
                s['active_indices'] = [j for j, b in enumerate(bits) if b == 1]

            elif 'count_set_bits' in a:
                n = _safe_int(v.get('n', 0))
                bits = [int(b) for b in format(max(0, min(n, 255)), '08b')]
                s['array_state'] = bits
                s['active_indices'] = [j for j, b in enumerate(bits) if b == 1]

            elif 'union_find' in a:
                import re as _re
                parent_str = str(v.get('parent', ''))
                nums = [int(x) for x in _re.findall(r'\d+', parent_str)]
                s['array_state'] = nums[:6] if nums else [0,1,2,3,4,5]
                a_node = _safe_int(v.get('a', 0))
                b_node = _safe_int(v.get('b', 0))
                s['active_indices'] = [min(a_node, 5)]
                s['comparing_indices'] = [min(b_node, 5)]

            elif 'activity' in a:
                start = _safe_int(v.get('start', 0))
                end = _safe_int(v.get('end', 0))
                sel = _safe_int(v.get('selected', 0))
                s['array_state'] = [1,4,3,5,0,6,5,7,8,11,12,14]
                s['sorted_indices'] = list(range(min(sel*2, 12)))

            elif 'fractional_knapsack' in a:
                total = _safe_int(v.get('total', 0))
                rem = _safe_int(v.get('remaining', 50))
                s['array_state'] = [60, 100, 120]
                taken = 50 - rem
                s['sorted_indices'] = [0] if taken >= 10 else []
                s['active_indices'] = [1] if taken < 30 else [2]

            elif 'huffman' in a:
                f1 = _safe_int(v.get('f1', 0))
                f2 = _safe_int(v.get('f2', 0))
                s['array_state'] = [5, 9, 12, 13, 16, 45]
                s['active_indices'] = [0, 1]
                merged = _safe_int(v.get('merged', 0))
                if merged > 0: s['sorted_indices'] = [0]

            elif 'group_anagram' in a:
                word = str(v.get('word', 'eat'))
                s['array_state'] = [ord(c) - 96 for c in word[:6] if c.isalpha()] or [5, 1, 20]

            elif 'top_k' in a:
                freq = _safe_int(v.get('freq', 1))
                s['array_state'] = [3, 2, 1]
                s['active_indices'] = [0] if freq >= 3 else [1] if freq >= 2 else [2]

            elif 'permutation' in a:
                cur = str(v.get('current', ''))
                import re as _re
                nums = [int(x) for x in _re.findall(r'\d+', cur)]
                s['array_state'] = nums if nums else [1, 2, 3]
                if nums: s['active_indices'] = [len(nums)-1]

            elif 'combination_sum' in a:
                chosen = _safe_int(v.get('chosen', 0))
                rem = _safe_int(v.get('remaining', 7))
                s['array_state'] = [2, 3, 6, 7]
                s['active_indices'] = [i for i, x in enumerate([2,3,6,7]) if x == chosen]
                s['sorted_indices'] = list(range(max(0, 4 - (rem // 2))))

            elif 'floyd' in a:
                dist = _safe_int(v.get('dist', 0))
                s['array_state'] = [0, 3, 5, 7, 8, 0, 2, 6, 5, 9, 0, 1, 2, 7, 9, 0]
                s['active_indices'] = [0]

            elif 'bellman' in a:
                weight = _safe_int(v.get('weight', 0))
                new_d = _safe_int(v.get('new_dist', 0))
                s['array_state'] = [0, 1, 3, 4]
                itr = _safe_int(v.get('iter', 0))
                s['active_indices'] = [min(itr, 3)]
                s['sorted_indices'] = list(range(min(itr, 4)))

            elif 'prim' in a:
                total = _safe_int(v.get('total', 0))
                s['array_state'] = [2, 1, 4, 5]
                s['sorted_indices'] = list(range(min(total // 2, 4)))
                s['active_indices'] = [0]

            elif 'kruskal' in a:
                total = _safe_int(v.get('total', 0))
                weight = _safe_int(v.get('weight', 0))
                s['array_state'] = [1, 2, 3, 4, 5]
                s['sorted_indices'] = list(range(min(total, 5)))
                s['active_indices'] = [weight - 1] if 0 < weight <= 5 else [0]

            elif 'bipartite' in a:
                color = _safe_int(v.get('color', 0))
                node = _safe_int(v.get('node', 0))
                s['array_state'] = [0, 1, 0, 1]
                s['active_indices'] = [min(node, 3)]
                s['sorted_indices'] = [i for i, c in enumerate([0,1,0,1]) if c == color]

            elif 'minimax' in a:
                node = _safe_int(v.get('node', 0))
                val = _safe_int(v.get('value', 0))
                s['array_state'] = [3, 5, 2, 9]
                s['active_indices'] = [min(node, 3)]

            elif 'rotten' in a:
                time = _safe_int(v.get('time', 0))
                fresh = _safe_int(v.get('fresh', 5))
                s['array_state'] = [2, 1, 1, 1, 1, 0, 0, 1, 1]
                done = 9 - fresh - 1
                s['sorted_indices'] = list(range(min(done, 9)))
                s['active_indices'] = [min(time, 8)]

            elif 'gas_station' in a:
                i = _safe_int(v.get('i', 0))
                curr = _safe_int(v.get('curr', 0))
                s['array_state'] = [-2, -2, -2, 3, 3]
                s['active_indices'] = [min(i, 4)]
                s['sorted_indices'] = list(range(min(i, 5))) if curr >= 0 else []

            elif 'convex_hull' in a:
                hull_size = _safe_int(v.get('hull_size', 0))
                s['array_state'] = [0, 1, 2, 3, 4, 5, 6, 7]
                s['sorted_indices'] = list(range(min(hull_size, 8)))

            elif 'tree_height' in a:
                node = _safe_int(v.get('node', 0))
                height = _safe_int(v.get('height', 0))
                s['array_state'] = [0, 1, 2, 1, 2, 1, 3]
                idx = [1,2,3,4,5,6,7].index(node) if node in [1,2,3,4,5,6,7] else 0
                s['active_indices'] = [idx]
                s['sorted_indices'] = list(range(min(height+1, 7)))

            elif 'lca' in a:
                node = _safe_int(v.get('node', 0))
                s['array_state'] = [1, 2, 3, 4, 5, 6, 7]
                s['active_indices'] = [min(max(0, node-1), 6)]

            elif 'validate_bst' in a:
                node = _safe_int(v.get('node', 0))
                valid = v.get('valid', True)
                s['array_state'] = [1, 2, 3, 4, 5, 6, 7]
                idx = min(max(0, node-1), 6) if node else 3
                s['active_indices'] = [idx]
                if valid: s['sorted_indices'] = [idx]

            elif 'trie' in a:
                path = str(v.get('path', v.get('word', '')))
                s['array_state'] = [ord(c) - 96 for c in path[:6] if c.isalpha()] or [1, 16, 16]
                s['active_indices'] = [len(path)-1] if path else []

            elif 'dijkstra' in a:
                new_d = _safe_int(v.get('new_dist', 0))
                weight = _safe_int(v.get('weight', 0))
                s['array_state'] = [0, 1, 3, 4]  # dist A,B,C,D
                s['active_indices'] = [0]
                s['sorted_indices'] = [0, 1] if new_d > 0 else [0]

        except Exception:
            pass  # Never crash — just skip enrichment

    return steps


# Override generate_execution_steps with enriched version
_base_generate = generate_execution_steps


def generate_execution_steps(code: str, language: str = "python", algo_hint: str = None) -> dict:
    result = _base_generate(code, language, algo_hint)
    result['steps'] = _enrich_steps(result['steps'], algo_hint or result.get('algorithm', ''))
    return result
