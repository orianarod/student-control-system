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

def display_students_info(student_records, show_gpa=False):
    top=0

    if not show_gpa:
        table_width=75
        print(f"┌{'─'*table_width}┐")
        print(f"│{'NAME':^20}│{'SECTION':^10}│{'SPANISH':^10}│{'ENGLISH':^10}│{'SOCIALS':^10}│{'SCIENCES':^10}│")
        
    else:
        table_width=97
        print(f"┌{'─'*table_width}┐")
        print(f"│{'NAME':^20}│{'TOP':^10}│{'GPA':^10}│{'SECTION':^10}│{'SPANISH':^10}│{'ENGLISH':^10}│{'SOCIALS':^10}│{'SCIENCES':^10}│")

    for student in student_records:
        name=student['full_name']
        section=student['section']
        spanish=student['spanish']
        english=student['english']
        social_sciences=student['social_sciences']
        science=student['science']
        top+=1
        gpa=student['gpa']

        if not show_gpa:
            print(f"│{name:^20}│{section:^10}│{spanish:^10}│{english:^10}│{social_sciences:^10}│{science:^10}│")
        else:
            print(f"│{name:^20}│{top:^10}│{gpa:^10}│{section:^10}│{spanish:^10}│{english:^10}│{social_sciences:^10}│{science:^10}│")
            
    print(f"└{'─'*table_width}┘")
    

def show_top_three(student_records):
        
    sorted_student_records=sorted(student_records, key=lambda student:student['gpa'], reverse=True)
    
    if len(student_records) <= 3:
        top_three=sorted_student_records
    else:
        top_three=sorted_student_records[:3]

    display_students_info(top_three,True)


def show_gpa(student_records):
    gpa_sum=0

    try:
        print(f'┌{'─'*20}┬{'─'*10}┬{'─'*10}┐')
        print(f"│{'NAME':^20}│{'SECT':^10}│{'GPA':^10}│")

        for student in student_records:
            print(f"│{student['full_name']:^20}│{student['section']:^10}│{student['gpa']:^10}│")
            gpa_sum+=student['gpa']

        global_gpa=gpa_sum/len(student_records)
        print(f'├{'─'*20}┼{'─'*10}┴{'─'*10}┤')
        print(f'│{'GLOBAL GPA':^20}│{global_gpa:^21}│')
        print(f"└{'─'*20}┴{'─'*21}┘")

    except ZeroDivisionError:
        print(f"└{'─'*20}┴{'─'*10}┴{'─'*10}┘")
        print('The system is empty. Global GPA calculation is not possible')



def show_failed_students(student_records):
    subjects=["spanish","english","social_sciences","science"]
    failed_students=[]

    for student in student_records:
        for subject in subjects:
            if student[subject] < 60:
                if student not in failed_students:
                    print(f'{student['full_name']} failed: ')
                print(f'{subject:>5}: {student[subject]}')
                failed_students.append(student)

    if len(failed_students)==0:
        print('All the students passed every subject')


def remove_student(student_records):

    try:
        if len(student_records)==0:
            raise ValueError('No students in the system')
        
        students_in_section=[]
        search_data=[]

        print('Provide the section of the student you would like to remove.')
        section=validations.is_section_valid()

        print(f'\n Students in section {section}:')

        for index, student in enumerate(student_records):
            if section==student['section']:
                student_search_data={'list_index': index, 'full_name': student['full_name']}
                search_data.append(student_search_data)
                students_in_section.append(student['full_name'])
                print(student['full_name'])

        if len(students_in_section)==0:
            print(f"No students in section {section}.")
        else:
            print('Provide the Full Name of the student you would like to remove.')
            student_name=validations.is_name_valid()

            if student_name in students_in_section:
                print('Student deleting action is permanent.')
                print(f'Are you sure of removing student {student_name} from section {section} from the system?')
                remove_student=validations.is_yes()

                if remove_student:
                    for student_search_info in search_data:
                        if student_name==student_search_info['full_name']:
                            student_records.pop(student_search_info['list_index'])
                    export_data_to_csv(student_records, "deleting_student")
                    print(f"{student_name} from section {section} has been permanently deleted from the system.")
                    return student_records

                else:
                    print("Deleting action has been cancelled")
        
            else:
                print(f'Student {student_name} does not exist in section {section}')

            return student_records

    except ValueError as error:
        print(error)


def exit_system(student_records):
    print('Would you like to save the data?')
    save=validations.is_yes()
    
    if save:
        export_data_to_csv(student_records)
        print('Saving changes...')

    print('Exiting...')
    print('Bye!')
    exit()

