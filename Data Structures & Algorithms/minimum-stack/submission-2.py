class MinStack:

    # This runs when we create a new MinStack object
    def __init__(self):
        
        # Create an empty list to use as our stack
        # Each item will be stored as:
        # (actual_value, minimum_value_so_far)
        self.stack = []


    # Add a value to the top of the stack
    def push(self, val: int) -> None:

        # Check if the stack is empty
        if not self.stack:

            # Since this is the first value:
            # - actual value = val
            # - minimum so far = val itself
            self.stack.append((val, val))

        else:
            # Get the minimum value stored in the current top element
            # self.stack[-1] gives the last tuple
            # [1] gives the minimum value from that tuple
            current_min = self.stack[-1][1]

            # Add a new tuple to the stack
            # First value  -> the actual value being pushed
            # Second value -> the minimum between:
            #                 1. the previous minimum
            #                 2. the new value
            self.stack.append((val, min(val, current_min)))


    # Remove the top element from the stack
    def pop(self) -> None:

        # Only pop if the stack contains at least one element
        if self.stack:

            # Remove the last element
            # Since a stack follows LIFO:
            # Last In → First Out
            self.stack.pop()


    # Return the value at the top of the stack
    def top(self) -> int:

        # self.stack[-1] gets the last tuple
        # [0] gets the actual value from that tuple
        return self.stack[-1][0]


    # Return the minimum value currently in the stack
    def getMin(self) -> int:

        # self.stack[-1] gets the top tuple
        # [1] gets the minimum value stored with it
        return self.stack[-1][1]