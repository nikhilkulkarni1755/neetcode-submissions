class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        combined = [(p, s) for p,s in zip(position, speed)]
        combined.sort(reverse=True)
        stack = []

        # for i in combined.sort()[::]:
        # for i in combined:
        for p, s in combined:
            stack.append((target-p)/s)
            if len(stack) > 1:
                # if stack[-1] > stack[-2]:
                if stack[-1] <= stack[-2]:
                    stack.pop()
        return len(stack)