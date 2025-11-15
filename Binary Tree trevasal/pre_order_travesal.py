from TreeNode import node1

output = []

def pre_order(node):
    if not node:
        return
    output.append(node)
    pre_order(node.left_node)
    pre_order(node.right_node)

pre_order(node1)
print(output)
