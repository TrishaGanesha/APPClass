#directory =storage unit,
#module=os,os.path,pathlib,shutil,glob,directory traversal
#os module functions
# os.getcwd()
# os.chdir(path)
# os.listdir(path)
# os.mkdir(path)
# os.makedirs(path)
# os.rmkdir(path)#remove empty dir
# os.rename(src,dst)
# os.walk(path)
# os.path.exists(path)
# shutil.rmtree()=to delete complete directory


#display the current working directory
import os
# print("current directory",os.getcwd())
# #current directory C:\APPClass

#create and list a directory
# folder="College"
# if not os.path.exists(folder):
#     os.mkdir(folder)
#     print("Directory created")
# else:
#     print("Directory already exists")
# print("Directory contents",os.listdir(folder))

#run 1
# Directory created
# Directory contents []

#run 2
# Directory already exists
# Directory contents []

# #remove directory
# folder="College"
# if os.path.exists(folder):
#     os.rmdir(folder)
#     print("Directory removed")
#empty dir
#Directory removed

#content in dir

# Traceback (most recent call last):
#   File "c:\APPClass\lab12.py", line 41, in <module>
#     os.rmdir(folder)
#     ~~~~~~~~^^^^^^^^
# OSError: [WinError 145] The directory is not empty: 'College'


#creating nested directory
# os.makedirs("College/MCA/Semester1",exist_ok=True)
# print(os.walk("APPCLASS"))
# print("Nested directories created")

#<generator object walk at 0x000002274CEF18B0>
#Nested directories created


#rename a directory,no duplicate of original is created
if os.path.isdir("College"):
    os.rename("College","NewRecord")
    print("Directory renamed")
else:
    print("oldrecords directory does not exits")
#Directory renamed

# folder="College"
# if os.path.exists(folder):
#     os.mkdir(folder)
# os.makedirs("College/Student",exist_ok=True)
# os.makedirs("College/Report",exist_ok=True)

# root_path='College'
# print(f"Walking through directory tree starting at:{root_path}\n")
# for dirpath,dirname,filenames in os.walk(root_path):
#     print(f"Current Directory Path:{dirpath}")
#     print(f"Subdirectories inside it:{dirname}")
#     print(f"Files inside it:{filenames}")
#     print("-"*40)
# Walking through directory tree starting at:College

# Current Directory Path:College
# Subdirectories inside it:['Report', 'Student']
# Files inside it:[]
# ----------------------------------------
# Current Directory Path:College\Report
# Subdirectories inside it:[]
# Files inside it:['image.jpeg', 'rep.csv']
# ----------------------------------------
# Current Directory Path:College\Student
# Subdirectories inside it:[]
# Files inside it:['text1.txt', 'text2.txt']
# ----------------------------------------


#os.path module
# os.path.join()
# os.path.exists()
# os.path.isfile()
# os.path.isdir()
# os.path.basename()
# os.path.dirname()
# os.path.splitext()
# os.path.abspath()

#working with a file path
# path=os.path.join("Amrita","MCA","marks.csv")
# if os.makedirs(path,exist_ok=True):
#     print("path created")
# print("Paths:",path)
# print("File name:",os.path.basename(path))
# print('Directory:',os.path.dirname(path))
# print("Extension:",os.path.splitext(path)[1])
# print("Extension:",os.path.splitext(path)[0])
# print("Extension:",os.path.splitext(path))
# print("Absolute path",os.path.abspath(path))
# Paths: Amrita\MCA\marks.csv
# File name: marks.csv
# Directory: Amrita\MCA
# Extension: .csv
# Extension: Amrita\MCA\marks
# Extension: ('Amrita\\MCA\\marks', '.csv')
# Absolute path C:\APPClass\Amrita\MCA\marks.csv

# path="Amrita"
# if os.path.isfile(path):
#         print("is file")
# elif os.path.isdir(path):
#       print("is directory")
# else:
#        print("-")

#is directory
import os

# path = r"C:\APPClass\College\Report\image.jpeg"

# if os.path.isfile(path):
#     print("It is a file")
# elif os.path.isdir(path):
#     print("It is a directory")
# else:
#     print("Path does not exist")
#It is a file


#pathlib module
#Path.cwd().home(),.exists(),.is_file(),is_dir(),.mkdir(),.iterdir(),.glob(),.rglob(),.name(),.suffix(),.parent()
from pathlib import Path
# folder=Path("MCA_Projects")
# folder.mkdir(exist_ok=True)
# print("folder:",folder)
# print("Exists:",folder.exists())
# print("Is directory:",folder.is_dir())
# print("Is file:",folder.is_file())
# print("Home directory:",folder.home())
# print("Current directory:",folder.cwd())
# print("Absolute path:",folder.resolve())


# folder: MCA_Projects
# Exists: True
# Is directory: True
# Is file: False
# Home directory: C:\Users\my.ac.p2mca25043
# Current directory: C:\APPClass
# Absolute path: C:\APPClass\MCA_Projects


# file=Path("Colleg/MCA/marks.png.csv")
# print("File",file)
# print("File name:",file.name)
# print("File extension",file.suffix)
# print("Multiple file extension",file.suffixes)
# print("Immediate directory",file.parent)
# print("Next immedate directory",file.parent.parent)

# File Colleg\MCA\marks.png.csv
# File name: marks.png.csv
# File extension .csv
# Multiple file extension ['.png', '.csv']
# Immediate directory Colleg\MCA
# Next immedate directory Colleg

# #Path.glob()-Matching enteries
file=Path("College/Student")

# for item in file.glob("*.txt"):
#     print("matching a pattern",item.name)
# print("\nlist all entries")
# for item in file.glob("*"):
#     print(item.name)

# matching a pattern text1.txt
# matching a pattern text2.txt

# list all entries
# text1.txt
# text2.txt

for item in file.rglob("*"):
    print(item.name)
# text1.txt
# text2.txt