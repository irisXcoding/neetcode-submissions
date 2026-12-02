class PrefixTreeNode:
    def __init__(self):
        self.is_end = False
        self.child = {}

class PrefixTree:

    def __init__(self):
        self.root = PrefixTreeNode()
        
    def _map(self, word):
        cur = self.root
        for c in word:
            if c not in cur.child:
                return None
            cur = cur.child[c]
        return cur


    def insert(self, word: str) -> None:
        cur = self.root
        for c in word:
            if c not in cur.child:
                cur.child[c] = PrefixTreeNode()
            cur = cur.child[c]
        cur.is_end = True


    def search(self, word: str) -> bool:
        node = self._map(word)
        return True if node and node.is_end else False
        

    def startsWith(self, prefix: str) -> bool:
        return True if self._map(prefix) else False
        
        