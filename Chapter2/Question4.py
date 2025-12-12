import dis

def calculate_sum(a, b):
    return a + b

dis.dis(calculate_sum)

"""
Bytecode Explanation:

LOAD_FAST:
- Loads a local variable onto the stack.
- Pushes the value of the variable from the function's local scope.

BINARY_ADD:
- Adds the top two items on the stack.
- Pops the two values, sums them, and pushes the result back.

RETURN_VALUE:
- Returns from the function.
- Pops the top value from the stack and returns it to the caller.

Python Virtual Machine (PVM) Stack Behavior:
- Stack-based (LIFO): Operations always use the top elements.
- Operand stack: Operands are popped from the stack, results are pushed back.
- No general-purpose registers: Unlike CPUs, PVM works entirely on the stack.
- Implicit operands: Instructions don't need explicit operands; they operate on stack top.
"""

