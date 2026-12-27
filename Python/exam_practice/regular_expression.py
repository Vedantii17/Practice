import re

text = "My phone number is 9876543210"
text1 = "I have 2 pens, 5 books and 10 pencils"
text2 = "My age is 25"
text3 = "Python123 is fun456"

result = re.findall(r'\d+', text)
numbers = re.findall(r'\d+', text1)
result2=re.findall(r"\*",text2)
result3=re.findall(r"\s",text3)
result4=re.findall(r"\w",text3)
result5=re.findall(r"\$",text3)

print(result)
print(numbers)
print(result2)
print(result3)
print(result4)
print(result5)