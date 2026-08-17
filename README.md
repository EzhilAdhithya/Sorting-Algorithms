# Sorting Algorithms

This repository contains implementations of various sorting algorithms in Python. 

## Included Algorithms

### Bubble Sort (`bubble_sort.py`)

A simple python script that implements the Bubble Sort algorithm.

#### Features:
- Takes a space-separated list of numbers as input from the user.
- Sorts the numbers using the bubble sort algorithm.
- Prints the step-by-step process of sorting, including:
  - Elements being compared and whether a swap occurred.
  - The state of the list after each pass.

#### How to run:

```bash
python bubble_sort.py
```

Then, enter your numbers separated by spaces when prompted.

Example:
```
Enter the list of numbers separated by spaces: 3 2 1
```

#### Sample Output:
```text
Swapped: 2 and 3
Swapped: 1 and 3
After pass 1: [2, 1, 3]
Swapped: 1 and 2
After pass 2: [1, 2, 3]
```

#### How it works:
Bubble Sort is a simple sorting algorithm that repeatedly steps through the list.
1. It compares the first two adjacent elements.
2. If the first element is greater than the second, they are swapped.
3. It moves on to the next pair of elements and repeats the comparison and swapping until the end of the list is reached. This completes one "pass". At the end of each pass, the largest element "bubbles up" to its correct position at the end.
4. The algorithm repeats this process for `n-1` passes (where `n` is the number of elements), ignoring the elements that are already sorted at the end.
