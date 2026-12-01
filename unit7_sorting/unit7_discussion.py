"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""


def bubble_sort(lst):
    """
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """

    # Copy of the original list.
    lst_copy = lst.copy()
    lst_len = len(lst_copy)

    # Outer loop to go through value
    for i in range(lst_len):
        # Allows for tracking if a swap happened.
        swapped = False

        # Inner loop to compare adjacent values
        for j in range(0, lst_len - i - 1):
            # Compares adjacent values and swaps if value on the left is higher
            # than value on the right.
            if lst_copy[j] > lst_copy[j+1]:
                lst_copy[j], lst_copy[j+1] = lst_copy[j+1], lst_copy[j]
                swapped = True


        # List is sorted if no swaps happened.
        if not swapped:
            break
    # Returns sorted list
    return lst_copy


def merge_sort(lst):
    """
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """

    # Returns the list if there are 1 or no items in the list.
    if len(lst) <= 1:
        return lst

    # Gets the midpoint.
    midpoint = len(lst)//2

    # Split the list recursively.
    left = merge_sort(lst[:midpoint])
    right = merge_sort(lst[midpoint:])

    return merge(left, right)


def merge(left, right):
    """
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """
    merged = []

    # Used as index for left
    i = 0

    # Used as index for right
    j = 0

    # Compare both items and appends the smaller to the merged list.
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    # This will append the rest of left if any are left
    merged.extend(left[i:])

    # This will append the rest of right if any are left
    merged.extend(right[j:])

    return merged



def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")
    print("TODO: Create an unsorted dataset and test both sorting algorithms.")

    # Creates an unsorted list containing at least 7 values.
    unsorted_lst = [99, 13, 4, 65, 35, 46, 88, 1]

    # Displays the original list.
    print(f"Original list: {unsorted_lst}\n")

    # Sorts the list using Bubble Sort.
    bubble_srt_lst = bubble_sort(unsorted_lst)

    # Sorts the same list using Merge Sort.
    merge_srt_lst = merge_sort(unsorted_lst)

    # Clearly labels and displays all results.
    print(f"Bubble Sort Results: {bubble_srt_lst}\n")
    print(f"Merge Sort Results: {merge_srt_lst}\n\n")





    # ===============================
    # DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")
    print("TODO: Create a second dataset and compare sorting results.")

    # Creates an unsorted list containing at least 7 values.
    unsorted_lst = [66, 32, 8, 1, 652, 6, 49, 3]

    # Displays the original list.
    print(f"Original list: {unsorted_lst}\n")

    # Sorts the list using Bubble Sort.
    bubble_srt_lst = bubble_sort(unsorted_lst)

    # Sorts the same list using Merge Sort.
    merge_srt_lst = merge_sort(unsorted_lst)

    # Clearly labels and displays all results.
    print(f"Bubble Sort Results: {bubble_srt_lst}\n")
    print(f"Merge Sort Results: {merge_srt_lst}\n\n")

    # ===============================
    # EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")

    # - Empty list
    empty_lst = []
    bubble_srt_lst_empty = bubble_sort(empty_lst)
    merge_srt_lst_empty = merge_sort(empty_lst)

    print("Empty List")
    print(f"Bubble Sort Results: {bubble_srt_lst_empty}\n")
    print(f"Merge Sort Results: {merge_srt_lst_empty}\n\n")

    # - Already sorted list
    sorted_lst = [2,5,9,12,65,89,100]
    bubble_srt_lst_sorted = bubble_sort(sorted_lst)
    merge_srt_lst_sorted = merge_sort(sorted_lst)

    print("Already Sorted List")
    print(f"Bubble Sort Results: {bubble_srt_lst_sorted}\n")
    print(f"Merge Sort Results: {merge_srt_lst_sorted}\n\n")

    # - Reverse-sorted list
    reverse_sorted_lst = [100, 96, 88, 73, 66, 53, 10, 6, 1]
    bubble_srt_lst_rvrs_srtd = bubble_sort(reverse_sorted_lst)
    merge_srt_lst_rvrs_srtd = merge_sort(reverse_sorted_lst)

    print("Reverse Sorted List")
    print(f"Bubble Sort Results: {bubble_srt_lst_rvrs_srtd}\n")
    print(f"Merge Sort Results: {merge_srt_lst_rvrs_srtd}\n\n")

    # - List with duplicate values
    duplicate_vals_lst = [1, 96, 88, 73,88, 53, 10, 6, 1]
    bubble_srt_lst_duplicates = bubble_sort(duplicate_vals_lst)
    merge_srt_lst_duplicates = merge_sort(duplicate_vals_lst)

    print("List With Duplicate Values")
    print(f"Bubble Sort Results: {bubble_srt_lst_duplicates}\n")
    print(f"Merge Sort Results: {merge_srt_lst_duplicates}\n\n")

    # - Single-element list
    single_item_lst = [88]
    bubble_srt_lst_single = bubble_sort(single_item_lst)
    merge_srt_lst_single = merge_sort(single_item_lst)

    print("Single-Element List")
    print(f"Bubble Sort Results: {bubble_srt_lst_single}\n")
    print(f"Merge Sort Results: {merge_srt_lst_single}\n\n")




if __name__ == "__main__":
    main()