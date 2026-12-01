def grades_validation(subject):
    while True:
        try:
            grade=int(input('{subject:>5} grade: ').strip())

            if grade<0 or grade>100:
                raise ValueError('Grades must be numbers between 0 and 100.')

            return grade

        except ValueError as error:
            print(f'{error} Try again:')

def yes_validation():
    while True:
        try:
            user_answer=input('(Y/N):').strip().upper()

            if user_answer=='Y':
                return True
            elif user_answer=='N':
                return False
            else:
                raise ValueError('Enter Y for YES or N for NO.')
        except ValueError as error:
            print(error)
