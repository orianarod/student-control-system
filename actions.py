import validations 
from data import export_data_to_csv

##adds more students to the existing school records
def add_new_students(student_records):
    add_new_student=True

    while add_new_student:

        student_data={}

        try:
            print(f'Provide information for student...')
            student_data['full_name']=validations.is_name_valid()
            student_data['section']=validations.is_section_valid()
            validations.student_exists(student_records, student_data['full_name'], student_data['section'])
            student_data['spanish']=validations.grade_value('Spanish')
            student_data['english']=validations.grade_value('English')
            student_data['social_sciences']=validations.grade_value('Social Sciences')
            student_data['science']=validations.grade_value('Science')
            student_data['gpa']=(student_data['spanish']+student_data['english']+student_data['social_sciences']+student_data['science'])/4
            student_records.append(student_data)

        except ValueError as error :
            print(f'{error} Student information will not be saved, please try again.')
            continue
        
        print('Would you like to add another student?')
        add_new_student=validations.is_yes()

    return student_records

def display_students_info(student_records):
    print(f"┌{'─'*75}┐")
    print(f"│{'NAME':^20}│{'SECTION':^10}│{'SPANISH':^10}│{'ENGLISH':^10}│{'SOCIALS':^10}│{'SCIENCES':^10}│")

    for student in student_records:
        name=student['full_name']
        section=student['section']
        spanish=student['spanish']
        english=student['english']
        social_sciences=student['social_sciences']
        science=student['science']
        print(f"│{name:^20}│{section:^10}│{spanish:^10}│{english:^10}│{social_sciences:^10}│{science:^10}│")

    print(f"└{'─'*75}┘")

#def show_top_three():

def exit_system(student_records):
    export_data_to_csv(student_records,'close_program')
    print('Saving changes...')
    print('Exiting...')
    print('Bye!')
    exit()

