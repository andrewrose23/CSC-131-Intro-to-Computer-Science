# Final Exam Challenge: Academic File Audit & Rebuilder

# =========================
# STEP 1: File Reading
# =========================

def read_student_file(filename):
    students = []
    try:
        with open(filename, "r") as file:
            for line in file:
                parts = line.strip().split()
                if len(parts) == 4:
                    name = parts[0]
                    score1 = int(parts[1])
                    score2 = int(parts[2])
                    score3 = int(parts[3])
                    students.append((name, score1, score2, score3))
    except IOError:
        print(f"Error: File {filename} could not be opened.")
    return students

# =========================
# STEP 2: Merge & Deduplicate
# =========================

def total_score(t):
    return t[1] + t[2] + t[3]

def merge_students(list1, list2):
    merged = []
    for student in list1:
        merged.append(student)
    for s2 in list2:
        found = False
        for i in range(len(merged)):
            s1 = merged[i]
            if s1[0] == s2[0]:  # same student name
                if total_score(s2) > total_score(s1):
                    merged[i] = s2  # replace with higher total
                found = True
                break
        if not found:
            merged.append(s2)
    return merged

# =========================
# STEP 3: Filter & Analyze
# =========================

def average_score(student):
    return (student[1] + student[2] + student[3]) / 3

def filter_students(students):
    clean = []
    for s in students:
        avg = average_score(s)
        if avg >= 60:
            clean.append(s)
    return clean

def class_average(students):
    total = 0
    count = 0
    for s in students:
        total += average_score(s)
        count += 1
    return total / count if count > 0 else 0

def find_highest_lowest(students):
    highest_avg = average_score(students[0])
    lowest_avg = average_score(students[0])
    high_names = [students[0][0]]
    low_names = [students[0][0]]

    for s in students[1:]:
        avg = average_score(s)
        if avg > highest_avg:
            highest_avg = avg
            high_names = [s[0]]
        elif avg == highest_avg:
            high_names.append(s[0])

        if avg < lowest_avg:
            lowest_avg = avg
            low_names = [s[0]]
        elif avg == lowest_avg:
            low_names.append(s[0])

    return highest_avg, high_names, lowest_avg, low_names

def above_below_counts(students, class_avg):
    above = 0
    below = 0
    for s in students:
        avg = average_score(s)
        if avg > class_avg:
            above += 1
        else:
            below += 1
    return above, below

# =========================
# STEP 4: Reorder & Output
# =========================

def reorder_students(students, class_avg):
    above = []
    below = []
    for s in students:
        avg = average_score(s)
        if avg > class_avg:
            above.append((s[0], round(avg, 2)))
        else:
            below.append((s[0], round(avg, 2)))

    # Manual sort by average descending
    def sort_desc(lst):
        for i in range(len(lst)):
            for j in range(i + 1, len(lst)):
                if lst[j][1] > lst[i][1]:
                    temp = lst[i]
                    lst[i] = lst[j]
                    lst[j] = temp
        return lst

    return sort_desc(above) + sort_desc(below)

# =========================
# MAIN EXECUTION
# =========================

file1_students = read_student_file("scores1.txt")
file2_students = read_student_file("scores2.txt")

merged = merge_students(file1_students, file2_students)
filtered = filter_students(merged)
class_avg = class_average(filtered)
high_avg, high_names, low_avg, low_names = find_highest_lowest(filtered)
above, below = above_below_counts(filtered, class_avg)
final_list = reorder_students(filtered, class_avg)

# =========================
# OUTPUT RESULTS
# =========================
print(f"Class average: {round(class_avg, 2)}\n")
print(f"Highest scorer(s) ({round(high_avg, 2)}): {', '.join(high_names)}")
print(f"Lowest scorer(s) ({round(low_avg, 2)}): {', '.join(low_names)}\n")
print(f"{above} students scored above average, {below} scored average or below.\n")
print("Final Ordered Student List:")
for name, avg in final_list:
    print(f"{name}: {avg}")
