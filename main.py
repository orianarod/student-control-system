import menu
from actions import actions

def main():

    student_records=[]

    match menu.menu():

        case 1:
            actions.add_new_students(student_records)
        case 2:
            actions.display_students_info(student_records)


if __name__ == '__main__':
    main()