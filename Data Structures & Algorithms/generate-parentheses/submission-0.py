class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        path = []
        def tranverse(s,e):
            if s==n and e ==n:
                res.append("".join(path))
                return
            # append ")"
            if e<n and e<s:
                path.append(")")
                tranverse(s,e+1)
                path.pop()
            # append "("
            if s<n:
                path.append("(")
                tranverse(s+1,e)
                path.pop()
        tranverse(0, 0)
        return res