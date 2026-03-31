#================================
# # 🟢 Level 1: Basics (Foundation Strong)
#================================

# 1. Create a string `"Python"` and print it.
language = 'python'
print(language)
# 2. Print the **first** and **last** character of a string.
name = 'junaid'
print(name[0],name[-1])
# 3. Take a string input from user and print it in **uppercase**.
cast = input("Enter your cast : ")
print(cast.upper())
# 4. Take a string and print its **length**.
best_teacher = input("Enter your best teacher name : ")
print(len(best_teacher))
# 5. Check whether `"a"` exists in `"Pakistan"`.
country_name = 'Pakistan'
print('a'in country_name) # ture 

#================================
# 🟡 Level 2: Indexing & Slicing
#=================================

# 6. Print characters from index 1 to 4 of `"Programming"`.
language ="Programming"
print("----------------")
for index,value in enumerate(language):
    print(index,':',value)
print("-----------------")
print("1 To 4 characters : ",language[1:5])
# 7. Print last 3 characters of a string.
print('Last three characters : ',language[8:]) 
# 8. Reverse a string using slicing.
print("Reversed string throug slicing :",language[10::-1]) 
# 9. Print every 2nd character of a string.
print("every 2nd character of a string :",language[0:11:2])
# 10. Remove first and last character using slicing.
print("Remove first and last character using slicing :",language[1:10])

#==================================
# 🟠 Level 3: String Operations
#==================================


# 11. Concatenate two strings `"Hello"` and `"World"`.
s1 = 'hello'
s2 = 'world'
print(s1+s2)
# 12. Repeat string `"Hi"` 5 times.
print('hi\n'*5)
# 13. Check if `"thon"` exists in `"Python"`.
lang = 'Python'
print('thon' in lang) # ture 
# 14. Check if `"z"` does NOT exist in `"Python"`.
print('z' not in lang) # false
# 15. Compare two strings `"apple"` and `"Apple"`.
s11 = 'apple'
s22 = 'Apple'
print(s11==s22)

#=====================================
# # 🔵 Level 4: String Methods (Core)
#=====================================

# 16. Convert `"python programming"` to uppercase.
lan_name = "python programming"
print(lan_name)
print("Upper case : ",lan_name.upper())
# 17. Convert `"PYTHON"` to lowercase.
l = 'PYTHON'
print('LOWER CASE : ',l.lower())
# 18. Convert `"hello world"` to title case.
l1 = "hello world"
print("Title : ",l1.title())
# 19. Capitalize `"python is easy"`.
l2 = "python is easy"
print('Capitalize : ',l2.capitalize())
# 20. Count how many times `"o"` appears in `"hello world"`.
c_count = "hello world"
print("O appears : ",c_count.count('o'))

#=====================================
# # 🟣 Level 5: Search & Replace
#=====================================

# 21. Find index of `"world"` in `"hello world"`.
find_word = 'hello world'
print(find_word.find('world'))
# 22. Replace `"Python"` with `"Java"` in `"I love Python"`.
replace_Word = 'I love python'
print(replace_Word.replace('python','java'))
# 23. Check if string starts with `"Hello"`.
print(find_word.startswith('hello'))
# 24. Check if string ends with `"World"`.
print(find_word.endswith('world'))



#=================================
# # 🔴 Level 6: Strip, Split, Join
#=================================

# 25. Remove spaces from `"  hello  "` using strip.
string = "  hello  "
print(string.strip()) # removing space 
# 26. Split `"apple,banana,mango"` into list.
str_list = "apple,banana,mango"
print(str_list.split(","))
# 27. Join list `['a','b','c']` with `-`.
characters =['a','b','c']
print('-'.join(characters))
# 28. Remove only left spaces from `"   Python"`.
l_space = "   Python"
print(l_space.lstrip())
# 29. Remove only right spaces from `"Python   "`.
r_space = "Python   "
print(r_space.rstrip())


#============================================
# # 🟤 Level 7: Input-Based (Real Practice)
#============================================

# 30. Take name input and print:
#     👉 `"Hello <name>, Welcome!"`
greet = input("Enter your name : ")
print(f"Hello <{greet}> ,Welcome")
# 31. Take a sentence and count total characters (excluding spaces).
any_sentence = input("Enter any sentence : ")
print(len(any_sentence.replace(" ","")))
# 32. Take a string and print:
# * first character
# * middle character
# * last character

cast = 'jamali'
print(cast[0])
print(cast[-1])
print(cast[2])


#==================================================
# # ⚫ Level 8: Logical String Problems (Important)
#===================================================

#----------------------------------------------------------
# 33. Check if a string is a **palindrome** (e.g. "madam").
#----------------------------------------------------------


check = 'madam'
new_check = check[4::-1]
print(check==new_check)

#------------------------------------
# # 34. Count vowels in a string.
#-----------------------------------

count_vowels = 'my name is junaid'
count = 0 
for i in count_vowels:   
    if i in ['a','e','i','o','u']:
        count+=1
print(count)    

#--------------------------------------
# 35. Count consonants in a string.
#--------------------------------------

count_consonants = 'my name is junaid'
count = 0 
for i in count_consonants:
    if i not in ['a','e','i','o','u']:
        count +=1
print(count)  

#----------------------------------------------      
# 36. Find the longest word in a sentence.
#----------------------------------------------      
intro = 'my name is junaid'
break_words = intro.split()
max_length = 0 
longest = ""
for i in break_words:
    if len(i)>max_length:
        max_length = len(i)
        longest = i 
print("---------------------------------------------------")        
print(f"Longest word in the sentence is : {longest}")   
print("---------------------------------------------------")        




#==========================================
# # 🔥 Level 9: Advanced (MUST DO)
#==========================================


#---------------------------------------------
# 37. Check if two strings are **anagrams**
#     👉 (e.g. "listen" & "silent")
#---------------------------------------------

a1 = 'listen'
a2 = 'silent'
sorted_string1=sorted(a1)
sorted_string2=sorted(a2)
print(sorted_string1 == sorted_string2)



#============================
# # 🚀 Challenge (REAL TEST)
#============================

# 38. Take a string and:
# * Convert to uppercase
# * Reverse it
# * Count vowels
# * Replace spaces with `_`

any_str = input("Enter any string : ")
print(any_str.upper())
print(any_str[len(any_str)::-1])
count = 0 
for i in any_str:
    if i in ['a','i','o','u']:
        count +=1
print(count)    

print(any_str.replace(" ","_"))

