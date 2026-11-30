# Class List Manager - Group 5
# MIS 211 Bonus Assignment (GitHub Teamwork)

names = ["Sara", "Noura", "Lama", "Reem", "Amal", "Lama"]

# ===== Each student adds her function BELOW this line =====
# Written by: Shahad (task 1)
def count_names(names):  
    return len(names)  

# Written by: Mashael (Task 3) 
def sort_names(names):
    return sorted(names)

# Written by: Aljohara (Task 2)
def search_name(names, name):
    return name in names 

# Written by: Renad (task 6)
def to_upper(names):
    return [name.upper() for name in names]



def main():
    print("Welcome to the Class List Manager!")
    print("Class list:", names)
    print("Number of names:", count_names(names))
    print("Sorted names:", sort_names(names))
    print("Is Sara in the list?", search_name(names, "Sara"))
    print("Uppercase names:", to_upper(names))
    # Each student calls her function here, for example:
    # print("Number of names:", count_names(names))


main()
