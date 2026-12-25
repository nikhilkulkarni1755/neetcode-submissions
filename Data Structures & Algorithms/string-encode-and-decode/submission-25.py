class Solution:

    def encode(self, strs: List[str]) -> str:
        # len + | + string

        result = ""

        for s in strs:
            result += f"{len(s)}|{s}"

        return result

    def decode(self, s: str) -> List[str]:
        result = []

        i = 0

        while i < len(s):
            j = i

            while s[j] != '|':
                j+=1

            length = int(s[i:j])

            result.append(s[j+1:j+1+length])
            i=j+1+length
            # print(i)

        return result
