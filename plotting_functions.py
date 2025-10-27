import matplotlib.pyplot as plt

def insertDict(item,d):
        for char in item:
                d[char] = d.get(char,0) + 1 #the zero is what is returned if char is not in d

def printDict(d):
        for key,value in d.items():
                print(key,value)

def barPlot(d,xlabel=None,ylabel=None,title=None):
        plt.bar(list(d.keys()), d.values())
        plt.xlabel(xlabel)
        plt.ylabel(ylabel)
        plt.title(title) 
        plt.show()