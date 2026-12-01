import actions.validations

def add_new_students():
    ##
    add_new_student=True
    add_new_students=[]

    while add_new_student:

        student_data={}
        try:
            print(f'Provide information for student...')
            student_data['full_name']=input('{:>5}Full name: ')
            student_data['section']=input('{:>5}Section: ')
            student_data['grades']['spanish']=grades_validation('Spanish')
            student_data['grades']['english']=validations('English')
            student_data['grades']['social_sciences']=validations('Social Sciences')
            student_data['grades']['science']=validations('Sciences')
        except ValueError as error :
            print(f'{error}. Student information will not be saved, please try again.')
            continue

        print('Would you like to add another student?')
        add_new_student=yes





def is_student_registered():
    ##

def