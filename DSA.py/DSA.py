# Assignment 1: Arrays
# University Course Registration Analytics

registration = [
    1023, 1050, 1023, 1102,
    1050, 1023, 1201, 1102,
    1300, 1023
]

# 1. Most Frequent Registrant
def most_frequent_student(registration):
    counts = {}

    for student in registration:
        if student in counts:
            counts[student] += 1
        else:
            counts[student] = 1

    highest = None
    maximum = 0

    for student, count in counts.items():
        if count > maximum:
            maximum = count
            highest = student

    return highest


# 2. Ordered Duplication
def ordered_duplication(registration):
    unique = []

    for student in registration:
        if student not in unique:
            unique.append(student)

    return unique


# 3. First Unique Student
def first_unique_student(registration):
    for student in registration:
        if registration.count(student) == 1:
            return student

    return None


# 4. Contiguous Subarray Sum
def subarray_sum_exists(registration, target):
    for start in range(len(registration)):
        total = 0

        for end in range(start, len(registration)):
            total += registration[end]

            if total == target:
                return True

    return False


# Main Program
target = 2125

print("Most Frequent Student:", most_frequent_student(registration))
print("Ordered Unique Students:", ordered_duplication(registration))
print("First non-repeating student:", first_unique_student(registration))
print("Subarray with target sum exists:", subarray_sum_exists(registration, target))
