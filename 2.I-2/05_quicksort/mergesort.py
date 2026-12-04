def merge(l, left, right, left_size, right_size):
    merged = [0] * (left_size + right_size)
    right_start = right - right_size + 1
    left_pointer = left
    right_pointer = right_start
    merged_pointer = 0
    while merged_pointer < len(merged):
        if right_pointer > right:
            merged[merged_pointer] = l[left_pointer]
            left_pointer += 1
        elif left_pointer == right_start:
            merged[merged_pointer] = l[right_pointer]
            right_pointer += 1
        elif l[left_pointer] <= l[right_pointer]:
            merged[merged_pointer] = l[left_pointer]
            left_pointer += 1
        elif l[left_pointer] > l[right_pointer]:
            merged[merged_pointer] = l[right_pointer]
            right_pointer += 1
        merged_pointer += 1

    for i in range(len(merged)):
        l[i + left] = merged[i]

def merge_sort(l):
    merge_sort_rec(l, 0, len(l) - 1)

def merge_sort_rec(l, left, right):
    if left >= right:
        return
    mid = left + ((right - left) // 2)
    merge_sort_rec(l, left, mid)
    merge_sort_rec(l, mid + 1, right)
    left_size = mid - left + 1
    right_size = right - mid
    merge(l, left, right, left_size, right_size)

l = [2, 4, 3, 1]
merge_sort(l)
print(l)
