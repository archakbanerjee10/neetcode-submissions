class StockSpanner:

    def __init__(self):
        self.stack =[]
        

    def next(self, price: int) -> int:
        n=len(self.stack)
        self.stack.append(price)
        count=1
        for i in range(n-1,-1,-1):
            if self.stack[i]<=price:
                count+=1
            else:
                break
        return count

        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)