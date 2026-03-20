# print(1+2)
# print(1-2)
# print(1/2)
# print(1*2)

# a=3
# b=5
# print("The value of",a, "+",b, "is", a+b)
# print("The value of",a,"-",b, "is", a-b)
# print("The value of",a,"*",b, "is", a*b)
# print("The value of",a,"/",b, "is", a/b)
# print("The value of",a,"%",b, "is", a%b)
# print("The value of",a,"**",b, "is", a**b)


# a=5
# b=8
# print(a*b)

# a= int(input("ENter your age :"))
# print("Your age is =", a)

# a= input("ENter your name :")
# print("My name is ", a)

# a= int(input("Enter your first no. : "))
# # print(int(a))
# b= int(input("Enter your second no. : "))
# # print(int(b))

# print("The value of", a,"+",b, "is", a + b)

# a = int(input("Enter your number :"))
# if a%2==0 : 
#     print("The number is even")
# else : 
#     print("The number is odd")

# age = int(input("Enter your age : "))

# if age >= 18 :
#     print("You are eligible to vote.")
# else : 
#     print("You are not eligible to vote.")

# age = int(input("Enter your age : "))
# if age < 13 : 
#     print("You are a child.")
# elif age <20 : 
#     print("You are a teenager.")
# elif age < 60 : 
#     print("You are a responsible adult.")
# else : 
#     print("You are a senior citizen.")

no = [1,-3,2,-4,5,9,10,-32,-45]
positive_num_count = 0
for number in no:  
    if number > 0:
        positive_num_count += 1

print("Final positive count is :", positive_num_count)

negative_num_count = 0
for number in no:  
    if number < 0:
        negative_num_count += 1

print("Final negative count is :", negative_num_count)