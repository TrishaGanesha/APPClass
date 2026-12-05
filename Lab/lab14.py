# #report generation
# import re
# from collections import Counter
# from datetime import datetime

# log_pattern=re.compile(#Captures the message,including spaces,after the log level
#     r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})"
#     r"\s+(INFO|WARNING|ERROR|CRITICAL|DEBUG)\s+(.*)$")
# #compile =string to python object
# counts=Counter
# timestamps=[]
# error_message=[]
# total_enteries=0
# invalid_entries=0

# with open("application.log","r",encoding="utf-8") as file:
#     for line_numbre,line in enumerate(file,start=1):
#         if not line.strip():
#             continue
#         match=log_pattern.fullmatch(line)
#         if  not match:
#             invalid_entries=1
#             continue
#         timestamp_text=match.group(1)
#         level=match.group(2)
#         message=match.group(3)

#         try:
#             timestamp=datetime.strftime(timestamp_text,"%Y-%m-%d %H:%M:%S")
#         except:
#             invalid_entries+=1
#             continue
#         total_enteries+=1
#         counts[level]+=1
#         timestamps.append(timestamp)
#         if level in("ERROR","CRITICAL"):
#             error_message.append(f"{timestamp_text} {level} {message}")
# with  open("log_report.txt","w",encoding="utf-8") as report:
#     report.write("APPLICATION LOG ANALYSIS REPORT\n")
#     report.write("="*40+"\n\n")
#     report.write(f"Total valid entries:{total_enteries}\n")
#     report.write(f"Invalid entries:{invalid_entries}\n\n")
#     report.write("LOG LEVEL SUMMARY\n")
#     report.write("-"*40+"\n")
#     for level in ["INFO","WARNING","ERROR","CRITICAL","DEBUG"]:
#         report.write(f"{level}:{counts[level]}\n")
#         report.write("\n ERROR AND CRITICAL MESSAGES\n")
#         report.write("-"*40+"\n")
#         if error_message:
#             for message in error_message:
#                 report.write(message+"\n")
#         else:
#             report.write("No errors or critical events found.\n")
#         report.write("\nTIMESTAMP SUMMARY\n")
#         report.write("-"*40+"\n")
#         if timestamps:
#             report.write(f"Earliest timestamp:{min(timestamps)}\n")
#             report.write(f"Latest timestamp: {max(timestamps)}\n")
#             report.write("No valid timestamps found.\n")
# print("Log analysis completed")
# print("Report saved as log_report.txt")

## Log analysis completed
## Report saved as log_report.txt


# #Fibonacci without memoization (with stack memory)
# def fibonacci(n):
#     if n<=1:
#         return n
#     return fibonacci(n-1)+fibonacci(n-2)
# print(fibonacci(6))
# #8

# #fibo using built in memoization
# from functools import lru_cache
# @lru_cache(maxsize=None)
# def fibonacci(n):
#     if n<=1:
#         return n
#     return fibonacci(n-1)+fibonacci(n-2)
# n=int(input("enter the number"))
# for i in range(n):
#     print(fibonacci(i))
# print("cache information:",fibonacci.cache_info())
# # enter the number6
# # 0
# # 1
# # 1
# # 2
# # 3
# # 5
# # cache information: CacheInfo(hits=8, misses=6, maxsize=None, currsize=6)


# #Fibonacci using without built in memoization
# memo={}
# def fibonacci(n):
#     if n in memo:
#         return memo[n]
#     if n<=1:
#         return n
#     memo[n]=fibonacci(n-1)+fibonacci(n-2)
#     return memo[n]

# for i in range(6):
#    print(fibonacci(i))
# # 0
# # 1
# # 1
# # 2
# # 3
# # 5

#Hashing hash funtion covert key into key values
#hash values are not guaranteed to be unique
#in python dictionary uses hashing

# text="Python is easy"
# words=text.lower().split()
# freq={}
# for word in words:
#     freq[word]=freq.get(word,0)+1
# print("using loop:\n",freq)

# #using counter
# from collections import Counter
# freq=Counter(words)
# print("\n using couter\n",freq)
# print("print most frequent word",freq.most_common(1))
# # using loop:
# #  {'python': 1, 'is': 1, 'easy': 1}

# #  using couter
# #  Counter({'python': 1, 'is': 1, 'easy': 1})
# # print most frequent word [('python', 1)]

#non repeated words
# flag=0
# print("\n non repeative words")
# for word in words:
#     if freq[word]==1:
#         print(word)
#         flag=1
# if not flag:
#     print("no non repeating words found")

# #  non repeative words
# # python
# # is
# # easy


#sliding window
#fixed size 
# arr=[2,4,6,8,10]
# k=3
# max_sum=float('-inf')
# for i in range(len(arr)-k+1):
#     current_sum=0
#     for j in range(i,i+k):
#         current_sum+=arr[j]
#     max_sum=max(max_sum,current_sum)

# print(max_sum)
# #24

# # #tc=O((n-k+1)k)=O(nk)
# arr=[2,4,6,8,10]
# k=3
# w_sum=sum(arr[:k])
# max_sum=w_sum
# start_index=0
# for i in range(k,len(arr)):
#     w_sum=w_sum-arr[i-k]+arr[i]
#     if w_sum>max_sum:
#         max_sum=w_sum
#         start_index=i-k+1
# max_subarray=arr[start_index:start_index+k]
# print("maximum sum",max_sum)
# print("ranging from",max_subarray)
# # maximum sum 24
# # ranging from [6, 8, 10]