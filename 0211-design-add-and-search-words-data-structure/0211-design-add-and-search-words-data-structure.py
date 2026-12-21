
class WordDictionary(object):

    def __init__(self):
        self.root = {}

    def addWord(self, word):
        current = self.root

        for ch in word:
            if ch not in current:
                current[ch] = {}
            current = current[ch]

        current['#'] = True

    def search(self, word):

        def find(current, index):

            if index == len(word):
                return '#' in current

            ch = word[index]

            if ch == '.':
                for key in current:
                    if key != '#' and find(current[key], index + 1):
                        return True
                return False

            if ch not in current:
                return False

            return find(current[ch], index + 1)

        return find(self.root, 0)
