import ast
code = "y = (4 * 5) - 3" 
tree = ast.parse(code) 
print(ast.dump(tree, indent=4))

"""
AST Overview:

- 'y' is assigned the value of a binary operation.
- The multiplication (4 * 5) is a BinOp node:
    left = Constant(4)
    op = Mult()
    right = Constant(5)

- The subtraction ((4 * 5) - 3) is another BinOp node:
    left = the multiplication BinOp
    op = Sub()
    right = Constant(3)

- In general, binary operations are represented as BinOp nodes with:
    left operand, operator (op), right operand.
"""