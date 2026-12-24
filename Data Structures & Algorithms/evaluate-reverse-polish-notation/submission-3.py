class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        

        for token in tokens:
            if token not in ["+", "-", "*", "/"]:                               
                stack.append(int(token))
            else:
                elm_1, elm_2 = stack.pop(), stack.pop()
                if token == "+":
                    stack.append(elm_2 + elm_1)
                elif token == "-":
                    stack.append(elm_2 - elm_1)
                elif token == "*":
                    stack.append(elm_2 * elm_1)
                if token == "/":
                    stack.append(int(elm_2 / elm_1))
        
        return stack[0]

                
                
                
