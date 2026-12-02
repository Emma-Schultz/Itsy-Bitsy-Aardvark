import csv

#Prints welcome message
def welcome_banner():
    print("---------------------------------")
    print("The Itsy Bitsy Aardvark")
    print("---------------------------------")

#Opens csv file and reads it, then returns as a list
def load_choices(file_name):
    choices_list = []
    with open(file_name, "r") as csv_file:
        csv_reader = csv.reader(csv_file)
        for row in csv_reader:
            choices_list.append(row)
    return choices_list

#Collects user choices from the choice list and returns the correspondiung words
def get_user_choices(choices_list):
    valid_options = ["a", "b", "c", "d", "e"]
    user_words = []

    for row in choices_list:
        category_description = row[0]
        word_choices = row[1:]

        #Collects a letter from the user as long as it is a valid letter
        print(f"\nPlease choose a {category_description}:")
        for i in range(len(word_choices)):
            letter = valid_options[i]
            print(f"{letter}) {word_choices[i]}")

        chosen_valid = False
        while not chosen_valid:
            user_input = input("Enter a choice (a-e): ").strip().lower()
            if user_input in valid_options:
                chosen_valid = True
                choice_index = valid_options.index(user_input)
                selected_word = word_choices[choice_index]

                user_words.append(selected_word.upper())
            else:
                print("Invalid choice. Please enter a, b, c, d, or e.")

    return user_words

#Reads the story text file and prints the chosen words in place of the placeholder text
def build_story(story_file_name, user_words):
    with open(story_file_name, "r") as file:
        story_lines = file.readlines()

    print("---------------------------------")
    print("Your Completed Story:")
    print("---------------------------------")

    for line in story_lines:
        completed_line = line.strip()
        for i in range(len(user_words)):
            place_holder = "_" + str(i + 1) + "_"
            completed_line = completed_line.replace(place_holder, user_words[i])
        print(completed_line)

#Prints the code :)
def main():
    welcome_banner()
    choices_file = "the_choices_file.csv"
    story_file = "the_story_file.txt"
    choices_data = load_choices(choices_file)
    selected_words = get_user_choices(choices_data)
    build_story(story_file, selected_words)

main()