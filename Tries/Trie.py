class TrieNode:
    def __init__(self, val):
        self.val = val
        self.children = {}
        self.isTerminating = False
        self.numWordsInPath = 1

class TrieImpl:
    def populateTrieFromArray(self, A = None):
        root = TrieNode('*')
        root.numWordsInPath = 0

        if A is None or len(A) == 0: 
            root.isTerminating = True
            return root

        for eachWord in A:
            root.numWordsInPath = (root.numWordsInPath + 1)
            currRoot = root

            for i in range(len(eachWord)):
                eachChar = eachWord[i]
                if eachChar not in currRoot.children:
                    newRoot = TrieNode(eachChar)
                    currRoot.children[eachChar] = newRoot
                else:
                    newRoot = currRoot.children[eachChar]
                    newRoot.numWordsInPath = (newRoot.numWordsInPath + 1)

                if i == len(eachWord)-1: newRoot.isTerminating = True
                currRoot = newRoot
                
        
        return root


    def arrayFromDictionary(self, root, currString=''):
        retval = []

        if root is None or (root.val == '*' and root.isTerminating): return retval

        if root.isTerminating or len(root.children) == 0:
            retval.extend([currString])
        
        for eachChild in sorted(root.children.keys()):
            retval.extend(self.arrayFromDictionary(root.children[eachChild], currString+eachChild))
        
        return retval
    

    def uniquePrefix(self, root, stringToCheck):
        uniquePrefix = ''

        nextRoot = root

        for eachChar in stringToCheck:
            uniquePrefix += eachChar

            if uniquePrefix == stringToCheck: return stringToCheck

            nextRoot = nextRoot.children[eachChar]

            if nextRoot.numWordsInPath == 1:
                return uniquePrefix

        

if __name__ == '__main__':
    obj = TrieImpl()
    dictionary = ['apple', 'adam', 'ape', 'apex', 'ball']
    # dictionary = ["bearcat","bears"]
    # dictionary = ["bearcat","bert"]
    dictionary = ['amputee', 'amaze', 'amuse', 'abacus', 'abate', 'abundant', 'abuse', 'abusive', 'amazing', 'armour', 'ample', 'amputate']
    # dictionary = ["zebra", "dog", "duck", "dove"]
    root = obj.populateTrieFromArray(dictionary)

    print(obj.arrayFromDictionary(root))

    for eachString in sorted(dictionary):
        print(obj.uniquePrefix(root, eachString))

    
