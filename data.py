import csv, re
from pathlib import Path
from validations import is_yes, student_exists

# Prompts the user to give a name to the file and creates and returns to full file path
def get_file_path(data_operation):
    folder_path=Path.home()/"Student Files"
    folder_path.mkdir(parents=True, exist_ok=True)#creating the directory for the file in case it doesn't exist
    pattern=r"^[A-Za-z 0-9]+$"

    while True:
        try:       
    
            file_name=input(f'Provide name of the file to {data_operation} (only text and numbers): \n')
            
            if not re.match(pattern, file_name): #evaluating file name format
                raise ValueError("File name doesn't follow the appropriate format.")

            file_path=f'{folder_path}\{file_name}.csv'

            if Path(file_path).exists() and data_operation=="export":
                raise FileExistsError(f'Another file exists with the name {file_name}.')

            if not Path(file_path).exists() and data_operation=='import':
                raise ValueError(f"No files with the provided name have been found in {folder_path}")
            
            return file_path
        
        except ValueError as error:
            print(error)

            print('Would you like to go back to the menu?')

            if is_yes():
                print('Going back to menu...')
                break
            else:
                print('Try again:')

        except FileExistsError as error:
            print(f'{error} Would you like to overwrite it?')

            overwrite_file_name=is_yes()

            if overwrite_file_name:
                return file_path            


def export_data_to_csv(student_records):

    try:
        if len(student_records)==0:
            raise ValueError('No data available to be saved. System is empty.')

        file_path=get_file_path('export')  
        
        with open(file_path, 'w', encoding='UTF-8',newline='') as csv_file:
            headers=student_records[0].keys()
            writer=csv.DictWriter(csv_file, fieldnames=headers)
            writer.writeheader()
            writer.writerows(student_records)
            print(f"Current data has been saved to {file_path}")
    
    except ValueError as error:
            print(error)

    


def import_data_from_csv(append,student_records=[]):

    if append==False:
        student_records=[]

    try:
        float_fields=["spanish", "english", "social_sciences", "science","gpa"]
    
        file_path=get_file_path('import')
    
        with open(file_path, 'r', encoding='UTF-8') as csv_file:
            file_reader=csv.DictReader(csv_file)

            for row in file_reader:
                for field in float_fields:
                    row[field]=float(row[field])

                if not student_exists(student_records, row['full_name'], row['section'],True):
                    student_records.append(row)

        print(f'Data has been imported from {file_path}')
        return student_records

    except TypeError:
        return []


