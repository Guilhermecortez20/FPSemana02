word1 = input("Insira a primeira palavra: ")
word2 = input("Insira a segunda palavra: ")


set1 = set(word1)
set2 = set(word2)


intersection = sorted(set1.intersection(set2))


print("".join(intersection))