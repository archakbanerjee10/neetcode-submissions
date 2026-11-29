class Solution:
    def calPoints(self, operations: List[str]) -> int:
        def push(stack,val):
            stack.append(val)
        def pop(stack):
            if len(stack)==0:return -1
            return stack.pop()
        stack=[]
        for op in operations:
            if op=="+":
                operand1=stack[-1]
                operand2=stack[-2]
                summation=operand1+operand2
                push(stack,summation)
            elif op == "D":
                top=stack[-1]
                push(stack,top+top)
            elif op == "C":
                delete=pop(stack)
            else:
                push(stack,int(op))
        return sum(stack)



