#Type_Casting
a= "1" 
b= "2"
print(a+b)
print(int(a)+int(b))
""" by using int here we are trying to convert a and b to integers,
#this is called "explicit" type casting """

c="moon"
d="light"
print(c+d)

""" print(int(c)+int(d)) → can't run, it will 
throw an error, cuz moon and light are
valid strings we can't convert /type caste
them into integers"""

#"Implicit" Type Casting
x=2.4
y= 1
print(x+y)
#Python automatically converts y to float 

m=5
print(type(m))
#Pythom automatically converts m to int

n=10.5
print(type(n))
#Pythom automatically converts n to float

o=m+n
print(type(o))
#Python automatically converts o to float as it is a float addition
