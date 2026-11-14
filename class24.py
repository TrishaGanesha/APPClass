#regular expressions =a regular expression is sequence of characters that defines a pattern used to search,validate,extract,or replace text
#RegEx can check whether a string contains the specified seacrh pattern
#Regular expressions are useful for:
# validating email addresses and phone number not authentication
# extracting dates,numbers,and identifiers from text
#seraching for specific words in documents
#replacing unwanted characters or text
#cleaning csv data and processing log files
#for example consider this text 
#student Anu scored 85 marks.Student Ravi scored 92 marks


#re module=python provides the built in re module for regular expression
#function re.serach(),match,fullmatch,findall,finditer,sub,split

#symbols/metacharacters are character with special meaning
#symbol .,^,$,*,+,?,\,\d,\w,\s,[abc],{n},{m,n},()
#sepcial sequence \A,\b,\B,\d,\D,\s,\S,\w,\W,\Z

#sets [arn] any one char present or not,[a-n],[^arn],[0123],[0-9],[0-5][0-9][a-zA-Z][+]

#Flag re.ASCII =re.A,re.DEBUG,re.DOTALL=re.S,re.IGNORECASE=re.I,reMULTILINE=re.M,reNOFLAG,re.UNICODE=re.U,re.VERBOSE=re.V

#re.search(),re.search()

import re
text="anu scpred 8r marks in python"

result=re.search(r"\d",text)
print(result.group())

text="anu scpred 8r marks in python"

result=re.findall(r"\d+",text)
print(result.group())

#serach
text="python is useful data"
result=re.search(r"data",text)
print(result.group(),result.start(),result.end())


text="python is useful data"
result=re.match(r"data",text)
print(result.group())#seraching for begining ,if i want to use match use boundarr
#diff match vs search


#re.sub replacing matching text

text="student 101 scored 90 marks"
result=re.sub(r"\d+","**",text)
print(result)