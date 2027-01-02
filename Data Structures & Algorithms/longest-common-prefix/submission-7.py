class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = ""
        index = 1

        if len(strs) == 1:
            # return ""
            return strs[0]

        prefix = strs[0][0:index]

        while index <= len(strs[0]):
            # internal check if index > than

            # go over all of the elements of the array and make sure all ohave the same prefix. 

            # 

            for i in range(1, len(strs)):
                # print(f"{strs[i]}, {strs[i][0:index]}")
                if len(strs[i]) < index or strs[i][0:index] != prefix:
                    # return prefix
                    # print('conditional return ')
                    return strs[0][0:index-1]

            index += 1
            if index <= len(strs[0]):
                prefix = strs[0][0:index]
            else:
                return prefix
            
        # print('end return ')
        return prefix

        