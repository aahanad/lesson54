class stack():
    def __init__(self):
        self.stack=[]
    def push(self,num):
        self.stack.append(num)
    def pop(self):
        self.stack.pop(-1)
    def clear(self):
        self.stack=[]
    def top(self):
        print (self.stack[-1])
    def print(self):
        print(self.stack)
    def size(self):
        print(len(self.stack))
    
s1= stack()
s1.push(2)
s1.push(6)
s1.push(7)
s1.push(9)
s1.push(8)
s1.print()
s1.pop()
s1.print()
s1.top()
s1.print()
s1.size()