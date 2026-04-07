list = ['apple', 'banana', 'watermelon','guava','mango']
print("the length of the word is:",len(list))
print("the first element is:",list[0] )
print("the last element is :",list[-1])
list.append('muskmelon')
print("the new list is:",list)
list.remove('guava')
print("removed list",list)
list.sort()
print("sorted list",list)
list.pop(0)
print("popped list",list)
list.reverse()
print("reverse list",list)
list[0:2+1]
print("slice list",list)
list.clear()
print("clear list",list)


