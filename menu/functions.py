import validations

#design and print menu layout
def display_menu():
    #printing top border of the menu
    print(f"┌{'─'*50}┐")
    print(f"│{'MENU':^50}│")
    #printing menu options
    print(f"│{1:>5}{" ":>5}{'Add new students':<40}│")
    print(f'│{2:>5}{" ":>5}{"List students' information ":<40}│')
    print(f'│{3:>5}{" ":>5}{"Show top 3 students (Highest GPA) ":<40}│')
    print(f'│{4:>5}{" ":>5}{"Show students' GPA ":<40}│')
    print(f'│{5:>5}{" ":>5}{"Show students who failed":<40}│')
    print(f'│{6:>5}{" ":>5}{"Remove student":<40}│')
    print(f'│{7:>5}{" ":>5}{"Export system data to CSV file":<40}│')
    print(f'│{8:>5}{" ":>5}{"Import data from CSV file":<40}│')
    print(f'│{9:>5}{" ":>5}{"Exit system":<40}│')
    print(f"└{'─'*50}┘")

#requests user input to select an option
def select_option():

    while True: 

        try:
            option = int(input("Select an option: ").strip())
            
            if option<1 or option>9:
                raise ValueError(f"{option} is not a valid option")
            
            return option
        
        except ValueError as error:
            print(error)



def main():
    display_menu()
    print(select_option())

if __name__=="__main__":
    main() 