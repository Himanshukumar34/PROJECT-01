# num=int(input("Enter your number for factorial :"))
# factorial=1
# for i in range(1,num+1):
#     factorial*=i

# print(f"Factorial of {num} is {factorial}")

# num1=input("Enter your password :")
# weak_password="abcdefghijklmnopqurstuvwxyz1234567890"
# medium_password="ABCDEFIHIJKLMNOPQURSTUVWXYZ"
# strong_password="!@#$%^&*()_+=-/~"
# for i,j,k in weak_password,medium_password,strong_password:
#     if k in num1:
#         print("strong password ")
#     elif j in num1:
#         print("medium password ")
#     else:
#         print("weak password")


num1=int(input("Enter your number n :"))
count=0
for i in range(1,num1+1):
    count+=i

print(f"sum of n number is {count}")

