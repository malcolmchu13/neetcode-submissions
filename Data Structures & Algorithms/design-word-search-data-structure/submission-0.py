class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        cur = self.root 
        for c in word: 
            if c not in cur.children: 
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.endOfWord = True 
            
        

    def search(self, word: str) -> bool:
        def dfs(i, cur):
            if i == len(word):                 # base case
                return cur.endOfWord
            c = word[i]
            if c == '.':                       # many choices
                for child in cur.children.values():
                    if dfs(i + 1, child):
                        return True
                return False
            if c not in cur.children:          # dead end
                return False
            return dfs(i + 1, cur.children[c]) # one choice
        return dfs(0, self.root)