class MyCircularQueue(object):
    def __init__(self, k):
        self.data = [0] * k
        self.k = k
        self.head = 0
        self.size = 0
    def enQueue(self, value):
        if self.isFull():
            return False
        self.data[(self.head + self.size) % self.k] = value
        self.size += 1
        return True
    def deQueue(self):
        if self.isEmpty():
            return False
        self.head = (self.head + 1) % self.k
        self.size -= 1
        return True
    def Front(self):
        if self.isEmpty():
            return -1
        return self.data[self.head]
    def Rear(self):
        if self.isEmpty():
            return -1
        return self.data[(self.head + self.size - 1) % self.k]
    def isEmpty(self):
        return self.size == 0
    def isFull(self):
        return self.size == self.k

# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()
