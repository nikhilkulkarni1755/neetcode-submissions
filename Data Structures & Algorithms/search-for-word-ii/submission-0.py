class TrieNode:
    def __init__(self):
        self.children = {}
        self.endofword = False

    def addWord(self, word):
        curr = self

        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.endofword = True

class Solution:
    def findWords(self, grid: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()

        for w in words:
            root.addWord(w)

        res, visited = set(), set()

        def dfs(r,c,node,word):
            if 0 <= r < len(grid) and 0 <= c < len(grid[0]) and (r,c) not in visited and grid[r][c] in node.children:
                visited.add((r,c))
                node = node.children[grid[r][c]]
                word += grid[r][c]
                if node.endofword:
                    res.add(word)

                dfs(r+1, c, node, word)
                dfs(r-1, c, node, word)
                dfs(r, c+1, node, word)
                dfs(r, c-1, node, word)
                visited.remove((r,c))
            else:return

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                dfs(r,c,root,"")

        return list(res)