from red_black_tree import RedBlackTree

def load_dictionary(rbt , file_name):
    try:
        with open(file_name, 'r') as file:
            for line in file:
                rbt.insert(line.strip().lower())
        print(f"Dictionary loaded successfully!")
    except FileNotFoundError:
        print(f"Error: {file_name} not found!")

def lookup_word(rbt , new_word):
    if rbt.search(new_word) != None:    #found
        return "YES"
    else:
        return "NO"

def print_info(rbt):
    print(f"size: {rbt.size}")          
    print(f"height: {rbt.get_height()}")
    print(f"black height: {rbt.get_black_height()}")

def insert_word(rbt , new_word , file_name):
    new_word = new_word.strip().lower()
    if rbt.search(new_word) != None:
        print("ERROR: Word already in the dictionary!")
    
    else:
        rbt.insert(new_word)
        with open(file_name , 'a') as file:
            file.write("\n" + new_word)
        print_info(rbt)


def main():
    rbt = RedBlackTree()
    file_name = "Dictionary.txt"
    load_dictionary(rbt, file_name)

    while True:
        print("\n===== English Dictionary =====")
        print("1. Insert Word")
        print("2. Look-up a Word")
        print("0. Exit")
        
        choice = input("Choose: ").strip()
        
        if choice == "1":
            word = input("Enter word to insert: ")
            insert_word(rbt, word, file_name)
        elif choice == "2":
            word = input("Enter word to look up: ")
            print(lookup_word(rbt, word))
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again!")   # handles wrong input

main()
        
