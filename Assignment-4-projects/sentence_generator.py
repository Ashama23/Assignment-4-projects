def make_sentence(word, part_of_speech):
    if part_of_speech == 0:
        print(f"I am excited to add this {word} to my vast collection of them!")
    elif part_of_speech == 1:
        print(f"It's so nice outside today it makes me want to {word}!")
    elif part_of_speech == 2:
        print(f"Looking out my window, the sky is big and {word}!")
    else:
        print("Invalid part of speech selected.")


def main():
    user_word = input("Please type a noun, verb, or adjective: ")
    pos_str = input("Is this a noun, verb, or adjective? Type 0 for noun, 1 for verb, 2 for adjective: ")
    pos_int = int(pos_str)
    make_sentence(user_word, pos_int)

if __name__ == '__main__':
    main()