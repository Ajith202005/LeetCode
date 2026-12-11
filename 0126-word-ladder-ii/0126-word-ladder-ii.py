from collections import defaultdict, deque

class Solution(object):
    def findLadders(self, beginWord, endWord, wordList):
        wordSet = set(wordList)

        if endWord not in wordSet:
            return []

        parents = defaultdict(list)
        queue = deque([beginWord])
        visited = {beginWord}
        found = False

        while queue and not found:
            level = set()

            for _ in range(len(queue)):
                word = queue.popleft()

                for i in range(len(word)):
                    for ch in 'abcdefghijklmnopqrstuvwxyz':
                        newWord = word[:i] + ch + word[i+1:]

                        if newWord in wordSet and newWord not in visited:

                            parents[newWord].append(word)

                            if newWord not in level:
                                level.add(newWord)

                                if newWord == endWord:
                                    found = True
                                else:
                                    queue.append(newWord)

            visited.update(level)

        if not found:
            return []

        result = []

        def backtrack(word, path):
            if word == beginWord:
                result.append(path[::-1])
                return

            for parent in parents[word]:
                backtrack(parent, path + [parent])

        backtrack(endWord, [endWord])

        return result