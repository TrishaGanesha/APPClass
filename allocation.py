import sys
import random
import math
from datetime import datetime
from collections import defaultdict
from itertools import combinations
from functools import reduce

# Student data: Name, Department, Marks
students = [
    ("Anita", "CSE", 85),
    ("Rahul", "CSE", 78),
    ("Priya", "CSE", 92),
    ("Kiran", "CSE", 80),

    ("Arjun", "AI", 88),
    ("Meena", "AI", 90),
    ("Ravi", "AI", 76),

    ("Sneha", "Data Science", 91),
    ("Vijay", "Data Science", 84),
    ("Divya", "Data Science", 87),

    ("Kavya", "Cyber Security", 89),
    ("Rohan", "Cyber Security", 82)
]

# 1. Accept team size from command line
if len(sys.argv) != 2:
    print("Usage: python allocation.py <team_size>")
    sys.exit(1)

try:
    team_size = int(sys.argv[1])
except ValueError:
    print("Error: Team size must be an integer.")
    sys.exit(1)

if team_size <= 0:
    print("Error: Team size must be greater than zero.")
    sys.exit(1)

if team_size > len(students):
    print("Error: Team size cannot exceed total students.")
    sys.exit(1)

# 2. Group students by department using defaultdict
department_groups = defaultdict(list)

for name, department, marks in students:
    department_groups[department].append((name, marks))

print("===== PROJECT TEAM ALLOCATION =====")
print("Team Size:", team_size)

# 3. Record allocation date
allocation_date = datetime.now().strftime("%d-%m-%Y")
print("Allocation Date:", allocation_date)

# 4. Display possible teams and select one team per department
for department, members in department_groups.items():

    print("\nDepartment:", department)

    # Generate all possible combinations
    possible_teams = list(combinations(members, team_size))

    if not possible_teams:
        print("Not enough students to form a team.")
        continue

    print("Number of Possible Teams:", len(possible_teams))

    # Randomly select one team
    selected_team = random.sample(possible_teams, 1)[0]

    print("\nSelected Team:")

    # 5. Display team members and marks
    team_marks = []

    for index, (name, marks) in enumerate(selected_team, start=1):
        print(f"{index}. {name} - {marks}")
        team_marks.append(marks)

    # 6. Calculate total marks using reduce()
    total_marks = reduce(
        lambda x, y: x + y,
        team_marks
    )

    print("Total Marks:", total_marks)

    # 7. Calculate average using math
    average_marks = math.floor(
        (total_marks / len(selected_team)) * 100
    ) / 100

    print(f"Average Marks: {average_marks:.2f}")