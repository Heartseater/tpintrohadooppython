import sys
import re
def map(filename):
    '''prend en entree un fichier txt
    et renvoie une liste de tous les mots qui existe de le fichier'''
    with open(filename, 'r') as file:
        text = file.read()
    words = re.findall(r'[a-zA-Z]+', text)
    return words

def main():
    #definir un mot comme une suite de caracte a-zA-Z
    if len(sys.argv) != 2:
        print(f"Usage: python {sys.argv[0]} <filename>")
        sys.exit(1)
    filename = sys.argv[1]
    words = map(filename)
    for word in words:
        print(word, ", 1")

if __name__ == "__main__":
    main()