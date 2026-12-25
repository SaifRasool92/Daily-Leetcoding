class Solution:
    def findWords(self, words: list[str]) -> list[str]:

        keyBoard = ["qwertyuiop", 
                    "asdfghjkl", 
                    "zxcvbnm"]

        ans = []

        for word in words:

            for row in keyBoard:
                if all(char in row for char in word.lower()):
                    ans.append(word)
                    break

        return ans