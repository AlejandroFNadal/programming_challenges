A Tree is balanced if the max difference between the depth of the children of any subtree is smaller or equal to 1.

Solution:

```
found_uneven = false
root:Node
def find_uneven(node):
    left_depth = 0
    right_depth = 0
    if node.left:
        left_depth = 1 + find_uneven(node)
    if node.right:
        right_depth = 1 + find_uneven(node)
    if abs(left_depth - right_depth) > 1:
        found_uneven = True
    return max(left_depth, right_depth)

```
