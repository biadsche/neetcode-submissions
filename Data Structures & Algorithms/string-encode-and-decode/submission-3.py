class Solution:

    def encode(self, strs: List[str]) -> str:
        chain = ""
        for word in strs:
            length = len(word)
            word = f"{length};{word}"
            chain += word
        print(chain)
        return chain

    def decode(self, s: str) -> List[str]:
        output = []

        i=0
        while i < len(s):
            l = i
            num = ''
            while s[l] != ';':
                num += s[l]
                l+=1
            n = int(num)
            string = s[l+1:l+1+n]
            output.append(string)
            i=l+1+n
        return output
