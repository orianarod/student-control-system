import actions.validations 

##adds more students to the existing school records
def add_new_students(student_records):
    add_new_student=True

    while add_new_student:

        student_data={}
        student_data['grades']={}
        try:
            print(f'Provide information for student...')
            student_data['full_name']=actions.validations.is_name_valid()
            student_data['section']=actions.validations.is_section_valid()
            actions.validations.student_exists(student_records, student_data['full_name'], student_data['section'])
            student_data['grades']['spanish']=actions.validations.grade_value('Spanish')
            student_data['grades']['english']=actions.validations.grade_value('English')
            student_data['grades']['social_sciences']=actions.validations.grade_value('Social Sciences')
            student_data['grades']['science']=actions.validations.grade_value('Science')
            student_data['gpa']=(student_data['grades']['spanish']+student_data['grades']['english']+student_data['grades']['social_sciences']+student_data['grades']['science'])/4
            student_records.append(student_data)

        except ValueError as error :
            print(f'{error}. Student information will not be saved, please try again.')
            continue
        
        print('Would you like to add another student?')
        add_new_student=actions.validations.is_yes()

    return student_records

def display_students_info(student_records):
    print(f"┌{'─'*60}┐")
    print(f"│{'NAME':^20}│{'SECTION':^10}│{'SPANISH':^10}│{'ENGLISH':^10}│{'SOCIAL SCIENCES':^10}│{'SCIENCES':^10}|")

    for student in student_records:
        name=student['full_name']
        section=student['section']
        spanish=student['grades']['spanish']
        english=student['grades']['english']
        social_sciences=['grades']['social_sciences']
        science=['science']
        print(f"│{name:^20}│{section:^10}│{spanish:^10}│{english:^10}│{social_sciences:^10}│{science:^10}|")

    print(f"└{'─'*50}┘")
