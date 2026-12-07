def merge(l, left, right, left_size, right_size):
    left_pointer = left
    right_pointer = left_pointer + left_size
    merged = [0] * (left_size + right_size)
    merged_pointer = 0

    while merged_pointer < len(merged):
        if l[left_pointer] <= l[right_pointer]:
            merged[merged_pointer] = l[left_pointer]
            left_pointer += 1
            merged_pointer += 1
        elif l[left_pointer] > l[right_pointer]:
            merged[merged_pointer] = l[right_pointer]
            right_pointer += 1
            merged_pointer += 1
    print(merged)
    print(left_pointer, right_pointer)

#    0  1  2  3  4  5  6  7  8  9  10 11
l = [0, 0, 2, 3, 4, 5, 1, 6, 7, 9, 0, 0]
#          |---------| <- levá půlka
#      pravá půlka -> |----------|
merge(l, 2, 9, 4, 4)