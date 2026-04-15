from bubble_sort import bubble_sort

def test_sorted():
    assert bubble_sort([3, 1, 2]) == [1, 2, 3]

def test_empty():
    assert bubble_sort([]) == []

def test_single():
    assert bubble_sort([1]) == [1]

def test_duplicates():
    assert bubble_sort([2, 2, 1]) == [1, 2, 2]

def test_negative():
    assert bubble_sort([-1, 0, 1]) == [-1, 0, 1]
