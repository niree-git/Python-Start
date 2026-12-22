# THIS IS THE BINARY SEARCH ALGORITHM IN PYTHON

def binary_search(arr, size, k):
    l,h,m = 0, size-1, 0

    while l<=h:
        m = (h+l)/2

        if m == k:
            return m
        
        elif m