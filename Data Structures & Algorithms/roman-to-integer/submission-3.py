class Solution:
    def romanToInt(self, s: str) -> int:
        values = {
            "I": 1,
            "V": 5,
            "X": 10,
            "L": 50,
            "C": 100,
            "D": 500,
            "M": 1000
        }

        result = 0
        i = 0

        # for i in range(len(s)):
        while i < len(s):
            print(f"result: {result}")
            print(s[i])
            if s[i] == "I":
                if i+1 < len(s):
                    if s[i+1] == "V":
                        print("V")
                        result += 4      
                        i+=2
                    elif s[i+1] == "X":
                        print("X")
                        result += 9
                        i+=2
                    else: 
                        print("Another I") 
                        result += values[s[i]]
                        i+=1
                else:
                    result += values[s[i]]
                    i+=1
            elif s[i] == "X":
                if i+1 < len(s):
                    if s[i+1] == "L":
                        result += 40
                        i+=2
                    elif s[i+1] == "C":
                        result += 90
                        i+=2
                    else:
                        result += values[s[i]]
                        i+=1
                else:
                    result += values[s[i]]
                    i+=1
            elif s[i] == "C":
                if i+1 < len(s):
                    if s[i+1] == "D":
                        result += 400
                        i+=2
                    elif s[i+1] == "M":
                        result += 900
                        i+=2
                    else:
                        result += values[s[i]]
                        i+=1
                else:
                    result += values[s[i]]
                    i+=1
            else:
                result += values[s[i]]
                i+=1

        return result
                    