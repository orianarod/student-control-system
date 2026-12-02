import data, menu, actions, validations
from pathlib import Path

def main():

    try:
        if Path('students_data_init.csv').exists():
            student_records=data.import_data_from_csv('init_program')
        else:
            student_records=[]    

        while True:        

            match menu.menu():

                case 1: ## add students
                    student_records=actions.add_new_students(student_records)
                case 2: ## display students
                    actions.display_students_info(student_records)
                case 3: ## show top 3
                    actions.show_top_three(student_records)
                case 4: ## show students gpa
                    actions.display_students_info(student_records, True)
                case 5: ## show students who failed
                    actions.show_failed_students(student_records)
                case 6: ## remove students
                    student_records=actions.remove_student(student_records)
                case 7: ##export students data to file
                    data.export_data_to_csv(student_records,'user_request')
                case 8: ##import data from csv file
                    student_records=data.import_data_from_csv('user_request')
                case 9:
                    actions.exit_system(student_records)

    except Exception as error:
        print(error)
        actions.exit_system(student_records)


if __name__ == '__main__':
    main()