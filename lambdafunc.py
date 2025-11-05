# Lambda Functions:-
# without lambda
def fun(a,b):
    return(a+b)
print(fun(5,4))
# with lambda
fun=lambda a,b:a+b
print(fun(10,20))


# write a lambda function to printsquare of a number
square=lambda a:a*a*a
print(square(2))
celloFar=lambda c:(9/5)*c+32
print (celloFar(37))


# write a lambda function to check even or odd 
# termary operations are one line if else statement
evenodd= lambda num: 'even' if num % 2==0 else 'odd'
print(evenodd(4))


names=['varun','teja','mahesh','sai','uday','vishnu']
names.sort(key=lambda name:len(name))
print(names)


# largest of two numbers
large=lambda a,b:'a is largest' if a>b else 'b is largest'
print(large(2,4))


# lambda with map() functions
list1=[1,2,3,4,5,6,7,8]
sqlist=list(map(lambda num:num**2 ,list1))
print(sqlist)


# lambda with filter function
list2=[1,2,3,4,5,6,7,8,9,10]
filterfun=list(filter(lambda num:num%2==0,list2))
print(filterfun)


# reduce function with lambda
from functools import reduce
list3=[1,2,3,4,5]
redfun=reduce(lambda num1,num2: num1+num2, list3)
print(redfun)

# sort a list of tuples based on second element
list4=[(1,2),(3,1),(5,0),(2,4)]
list4.sort(key=lambda x:x[1])
print(list4)
# sort a list of dictionaries based on age
list5=[{'name':'varun','age':24},{'name':'teja','age':22},{'name':'mahesh','age':25}]
list5.sort(key=lambda x:x['age'])
print(list5)
