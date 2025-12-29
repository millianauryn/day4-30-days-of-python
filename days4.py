str_thirty = 'Thrity' #concatenate the srtings
str_days = 'Days'
str_of = 'of'
str_python = 'Python'
full_sentence = str_thirty + ' ' + str_days + ' ' + str_of + ' ' + str_python
print(full_sentence) # Thirty Days of Python

str_coding = 'coding'  #concatenate the strings
str_for = 'for'
str_all = 'all'
full_sentence = str_coding + ' ' + str_for + ' ' + str_all
print(full_sentence.title()) #Coding For All

company = 'Coding For All' # assign the string to a variable
print(company) #print the variable
print(len(company)) # print the length of the string
print(company.upper()) # print the string in uppercase
print(company.lower())  # print the string in lowercase
print(company.capitalize()) # print the string with the first letter capitalized
print(company.title())  # print the string in title case
print(company.swapcase())   # print the string with swapped case

print(company[0])  # print the first character of the string

print(company.find('Coding'))  # find the index of the first occurrence of 'Coding'

print(company.replace('Coding', 'Python'))  # replace 'Coding' with 'Python'

word = 'Python for Everyone'
print(word.replace('Everyone', 'All'))  # replace 'Everyone' with 'All'

company = 'Coding For All'
print(company.split())  # split the string into a list of words

tech_company = 'Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon'
print(tech_company.split(', '))  # split the string of companies into a list

print(company[-1])  # slice the string to get 'L'

print(company[11])  # slice the string to get 'Coding'

print(word[0:18:7])  # slice the string to get 'PFE'

print(company[0::7])  # slice the string to get 'cf'

print(company.index('C'))  # find the index of 'C'

print(company.index('F'))  # find the index of 'F'

print(company.rfind('l'))  # find the last index of 'l'

sentence_one= 'You cannot end a sentence with because because because is a conjunction'
print(sentence_one.find('because'))  # find the index of the first occurrence of 'because'
print(sentence_one.rfind('because'))  # find the last index of 'because'
print(sentence_one[31:54])  # slice the string to get

print(company.startswith('Coding'))  # check if the string starts with 'Coding'
print(company.endswith('Coding'))  # check if the string ends with 'Coding'

print('   Coding For All   '.strip())  # remove the leading and trailing 

sentence_two = '30DaysOfPython'
print(sentence_two.isidentifier()) # False, because it starts with a number
sentence_three = 'thirty_days_of_python'
print(sentence_three.isidentifier()) # True

python_libraries = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
print('# '.join(python_libraries))  # join the list of libraries into a string

print('I am enjoying this challenge. \nI just wonder what is next.')

print('Name\tAge\tCountry\t\tCity\nMaxi\t18\tIndonesia\tBanjarmasin')

print('radius = 10.\narea = 3.14 * radius **2\narea of a circle with radius 10 is 314 meters square.')

a = 8
b = 6
print(f'{a} + {b} = {a +b}')
print(f'{a} - {b} = {a - b}')
print(f'{a} * {b} = {a * b}')
print(f'{a} / {b} = {a / b:.2f}')
print(f'{a} % {b} = {a % b}')
print(f'{a} // {b} = {a // b}')
print(f'{a} ** {b} = {a ** b}')
