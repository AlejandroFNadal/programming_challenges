

def max_diameter_of_tree(node: dict):
    max_depth = 0     

    def recursive_find_depth(node):
        nonlocal max_depth
        left_depth = 0
        right_depth = 0
        if node.left:
            left_depth = 1 + recursive_find_depth(node.left)
        if node.right:
            right_depth = 1 + recursive_find_depth(node.right)
        if max_depth < left_depth + right_depth:
            max_depth = left_depth + right_depth
        return max(left_depth, right_depth)
    recursive_find_depth(node)
    return max_depth



