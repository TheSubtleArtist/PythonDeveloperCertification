valid_file_path="assets/600-project-files/file_01.txt"
invalid_file_path="assets/file_o1.txt"

if __name__ == "__main__":
    try:
        with open(valid_file_path, mode='rb') as open_file:
            print(open_file.read())
            test_error= 2 + 'string'
    except FileNotFoundError:
        print("this file not found")
    except TypeError:
        print("There was a type error.")
    except:
        print("This is the general error catcher statement")
    finally:
        print("This line always runs, whether there was an error or not")
        exit(1)
    
    