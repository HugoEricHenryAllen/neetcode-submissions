class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        data = [[p,s] for p,s in zip(position, speed)]
        data = sorted(data, key=lambda data: data[0])

        pos = [data[i][0] for i in range(len(data))]
        sp = [data[i][1] for i in range(len(data))] 

        arrival = [ (target - pos[i])/sp[i] for i in range(0, len(position)) ]
        
        stack = []

        for i in reversed(range(len(pos))):
            if not stack:
                stack.append(i)
            if arrival[i] > arrival[stack[-1]]:
                stack.append(i)
            else:
                continue 

        return len(stack)

    
