import math

#given information
pizzaslices = 8

#ask how many slices of pizza is each family member eating, in this case there are 4 family members.
person1 = int(input('How many slices of pizza is mom going to eat?: '))
person2 = int(input('How many slices of pizza is dad going to eat?: '))
person3 = int(input('How many slices of pizza is son going to eat?: '))
person4 = int(input('How many slices of pizza is daughter going to eat?: '))

#calculating how many slices are eaten in total
totalslices = person1 + person2 + person3 + person4
totalslicesint = int(totalslices)

#calculate amount of whole pizzas needed. wholepizza = number of pizzas needed to order. leftovern = number of pizza slices leftover.
wholepizza = math.ceil(totalslices/pizzaslices)
leftover = (pizzaslices*wholepizza)-totalslices
#leftover = totalslices%pizzaslices


#state the outputs
print('The number of pizzas that must be ordered is:', wholepizza)
print('The amount of leftover slices is:', leftover)

