#!/usr/bin/env python
# coding: utf-8

# # sana ali
# # FA25-BBD-079
# # Question no.1

# In[1]:


i=1
while i<11:
    print(i)
    i+=1
    


# # Question no.2

# In[2]:


i=int(input('enter a starting number: '))
while i >0:
    print(i)
    i-=1


# # Question no.3

# In[20]:



N = int(input('enter a positive integar n: '))
total =0
i=1

while i <= N:
    total+=i
    i+=1
    
print(f"the sum form 1 to{ N} is  :{total}" )
    


# # Question no.4

# In[4]:


count=1
i = int(input('enter any number: '))
while count<11:
    print(i*count)
    count+=1


# # Question no.5

# In[8]:



while True:
    if i<0:
        i = int(input('enter a positive number: '))
    else:
        print(i)
        break


# # Question no.6

# In[16]:


password='admin123'

while True:
    
    if i !=password: 
        i=input('enter the correct password: ')
    else:
        print(i)
        break


# # Question no.8

# In[23]:


while True:
    i=int(input('enter number: '))
    total+=i
    if i==0:
        print(f"the total is :{total}")
        break


# # Question no.9

# In[31]:


number = 101
while number % 7 != 0:
    number += 1

print(f"The first number greater than 100 that is divisible by 7 is {number}.")


# # Question no.10

# In[35]:


num= 25
attempt=0
while True:
    i=int(input('guess the secret num: '))
    attempt+=1
    if i>num:
        print('too high')
    elif i <num:
        print('too low')
    if i==num:
        print(f"congratulaions you have passed the guess with {attempt} attempts. ")
        break


# # Question no.7

# In[39]:


n= int(input('énter a number: '))
n = abs(n)
count= 0 
if n==0:
    count =1
else:
    while n>0:
        n//=10
        count+=1
print('number of digits:' ,count)

