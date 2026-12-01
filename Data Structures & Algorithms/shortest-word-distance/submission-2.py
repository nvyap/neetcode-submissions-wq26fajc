class Solution:
    def shortestDistance(self, wordsDict: List[str], word1: str, word2: str) -> int:
        hm = {}
        one,two = -100,-100
        for i,word in enumerate(wordsDict):
            if word==word1:
                one = i
                if two<0: res = abs(one-two)
                else: res = min(res,abs(one-two))
            if word == word2:
                two = i
                if one<0: res = abs(one-two)
                else: res = min(res,abs(one-two))
        print(one,two)
        return res
        

