class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        vals = {}

        for i in nums:
            if i in vals:
                vals[i] += 1
            else:
                vals[i] = 1
        
        res = [[] for i in range(len(nums)+1)]

        

        for key, v in vals.items():
            res[v].append(key)

        print(res)
        print(vals)


        counter = 0
        result = []
        for i in range(len(res) - 1, -1, -1):
            a = res[i]
            print(f"a: {a}")
            if counter >= k:
                break
            if a != []:
                count = 0
                while counter < k and count < (len(a)):
                    print(f"a[count]: {a[count]}, k: {k}")
                    result.append(a[count])
                    count+=1
                    counter += 1

        return result

