import matplotlib.pyplot as plt
word = 'brontosaurus and tyrannosaurus and aptosaurus'
d = dict()
for char in word:
        d[char] = d.get(char,0) + 1  #the zero is what is returned if char is not in d
print(d)

plt.bar(list(d.keys()), d.values())
plt.ylabel('Counts')
plt.title('Frequency of letters') 
plt.show()