def dfs(arr, index, path):

    # Base condition
    if index == len(arr):
        print(path)
        return

    # Include the current element
    path.append(arr[index])
    dfs(arr, index + 1, path)

    # Backtracking (remove the element)
    path.pop()

    # Exclude the current element
    dfs(arr, index + 1, path)


arr = [1, 2, 3]

dfs(arr, 0, [])