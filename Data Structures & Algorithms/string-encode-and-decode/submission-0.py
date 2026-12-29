class Solution:

    def encode(self, strs: List[str]) -> str:
        result = []
        for string in strs:
            length = len(string)
            result.append(f"{length}{string}")

        return "".join(result)

    def decode(self, s: str) -> List[str]:
        result = []
        index = 0
        while index < len(s):
            word_length = int(s[index])
            next_index = index + word_length + 1
            word = s[index+1:next_index]
            result.append(word)
            index = next_index

        return result
