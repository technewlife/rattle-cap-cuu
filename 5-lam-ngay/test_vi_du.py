from xep import xep

assert xep([3, 1, 2]) == [1, 2, 3]
assert xep([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
assert xep([]) == []
print("3 bài test: qua hết")
