#string slicing
names= "Hamna,Zainab"
print(names[0:5])
print(names[6:12])

fruit= "Cherry"
fruitlen = len(fruit) #function len() is used to find a lenth of a string.
print("Cherry is a ", fruitlen, "letter word")

print("Slicing Mango")
print("=============")
print(fruit[0:4]) #including 0 but not 4
print(fruit[1:4])#including 0 but not 4
print(fruit[2:5])
print(fruit[ :4])# it considers 0 as default there
print(fruit [:])# it considers the lenth of a string →print (fruit[ 0 : len(fruit)])  means    print (fruit [0:6]) → decoded into simple code
print ("Negative Slicing")
print("=================")

print (fruit[0:-2])# it subracts the given index num from the length of a string just like = print( fruit[0: len(fruit)-2 ]) →[0:6-2] → [0:4] → now decoded

print (fruit [-1:-3]) # follows th same pattern as above here it subtracts both sides by lenght of a string → in simple code it will look like [6-1 : 6-3] ] « hence 6 is the length of the string named fruit. bcz its always (n-1) so (6-1 = 5) & that's understood . So it will be like [5:3] that doesn't make sense...!

print (fruit [-3:-1]) # same pattern again but phr bhii well explained in notes
