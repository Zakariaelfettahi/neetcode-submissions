class Solution:

    def encode(self, strs: List[str]) -> str:
        length_elements =[]
        for s in strs:
            length_elements.append(f"{len(s)}#{s}")
        return "".join(length_elements)
    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            start = j + 1
            end = start + length
            result.append(s[start:end])
            i = end
        return result