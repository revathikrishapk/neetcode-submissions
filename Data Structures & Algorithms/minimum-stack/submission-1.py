class MinStack:

    def __init__(self):
        self.stack=[]

    def push(self, val: int) -> None:
        if not self.stack:
            self.stack.append((val,val))#first val is the original value
        else:
            self.stack.append((val,min(self.getMin(),val)))
            #update the min upto thisnew val if its smaller than current min

    def pop(self) -> None:
        if self.stack:
            return self.stack.pop()
        

    def top(self) -> int:
        return self.stack[-1][0]
        

    def getMin(self) -> int:
        return self.stack[-1][1]
        
