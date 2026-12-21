class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs) == 0:
            return "\t"
        return "\n".join(strs)
        

    def decode(self, s: str) -> List[str]:
        if s is "\t":
            return []
        return s.split("\n")