from plotting_functions import *

word = 'brontosaurus and tyrannosaurus and aptosaurus'
d = dict()
insertDict(word,d)
printDict(d)
barPlot(d,None,"Counts","Frequency of Letters")