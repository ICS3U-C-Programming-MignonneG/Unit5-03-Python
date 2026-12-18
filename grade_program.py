#!/usr/bin/env python3
# Created by: Mignonne Gihozo
# Created on: 12/11/2026
# This program calculates 4 levels and converts the grade to a percentage.




def main():
    level = input(
        "Enter a grade level (4+, 4, 3+, 3, 3-, 2+, 2, 2-, 1+, 1, 1-): "
    ).strip()
    mark = calc_mark(level)
    if mark is not None:
        print(f"Percentage: {mark}%")




def calc_mark(level):
    # This function calculates the mark based on the level.
    if level in ("4", "4+"):
        print("Excellent work! Keep up the good work!")
        return range(90, 100) if level == "4+" else 90
    elif level == "4-":
        print("Good job! Keep up the good work!")
        return range(85, 89)
    elif level == "3+":
        print("Good job! keep up the good work!")
        return range(84, 86)
    elif level == "3":
        print("Good job! keep up the good work!")
        return range(82, 84)
    elif level == "3-":
        print("Good job! keep up the good work!")
        return range(80, 82)
    elif level == "2+":
        print("Nice try! You can do better than that!")
        return range(75, 79)
    elif level == "2":
        print("Nice try! You can do better than that!")
        return range(70, 74)
    elif level == "2-":
        print("Nice try! You can do better than that!")
        return range(65, 69)
    elif level == "1+":
        print("You can do better than that!")
        return range(62, 64)
    elif level == "1":
        print("You can do better than that!")
        return range(55, 59)
    elif level == "1-":
        print("You can do better than that!")
        return range(50, 54)
    else:
        print(
            "Invalid input. Please enter a valid grade level "
            "(4+, 4, 4-, 3+ , 3, 3-, 2+, 2, 2-, 1+, 1, 1-)."
        )
        return None




if __name__ == "__main__":
    main()


