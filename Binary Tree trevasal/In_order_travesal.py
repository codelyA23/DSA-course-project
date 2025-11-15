from TreeNode import node1

output = []

def in_order(node):
    if not node:
        return
    in_order(node.left_node)
    output.append(node)
    in_order(node.right_node)

in_order(node1)
print(output)