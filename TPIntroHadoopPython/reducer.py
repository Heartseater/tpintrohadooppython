import sys
import mapper
def reduce(mapped_data):
    '''prend en entree une liste mot
    et renvoie un dictionnaire avec le compte de chaque mot'''
    word_count = dict()
    for word in mapped_data:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1
    return word_count

def main():
    if len(sys.argv) != 2:
        print(f"Usage: python {sys.argv[0]} <filename>")
        sys.exit(1)
    filename = sys.argv[1]
    mapped_data = mapper.map(filename)
    reduced_data = reduce(mapped_data)
    for word, count in reduced_data.items():
        print(f"{word}\t{count}")

if __name__ == "__main__":
    main()