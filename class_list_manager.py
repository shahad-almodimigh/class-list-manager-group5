# Class List Manager - Group 5
# MIS 211 Bonus Assignment (GitHub Teamwork)

names = ["Sara", "Noura", "Lama", "Reem", "Amal", "Lama"]

# ===== Each student adds her function BELOW this line =====
# Written by: Shahad (task 1)
def count_names(names):  
    return len(names)  

def main():
    print("Welcome to the Class List Manager!")
    print("Class list:", names)
    print("Number of names:", count_names(names))
    # Each student calls her function here, for example:
    # print("Number of names:", count_names(names))


main()

# Written by: Mashael (Task 2)
def sort_names(names):
    return sorted(names)


def main():
    print("Welcome to the Class List Manager!")
    print("Class list:", names)
    print("Number of names:", count_names(names))
    print("Sorted names:", sort_names(names))
    # Each student calls her function here, for example:
    # print("Number of names:", count_names(names))


main()
