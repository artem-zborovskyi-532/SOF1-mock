# 1. (15 Marks) Basic Programming structure
    # The code for this question must be written in the provided file question_1.py
    # Word ladders are a type of puzzle. You are given a start word, and an end word. The aim is
    # to change the start word to the end word, by changing only a single character at each step
    # and each step must make an actual word. For example:
        # COLD
        # CORD
        # CARD
        # WARD
        # WARM
    # Define a function named check_sequence, that takes a list of words, and checks that
    # they are a sequence as described above. The list must have 3 or more words to be valid,
    # and all words must be the same length. The function should raise a value error if there is
    # less than three words in the list, or if the words are not all equivalent in length. The
    # function should output a string that indicates which letter has been changed by inserting
    # an asterisk (*) on either side. For example:
        # >>> check_sequence(['cold', 'cord', 'card', 'ward', 'warm'])
        # ['cold', 'co*r*d', 'c*a*rd', '*w*ard', 'war*m*']
    # If the list entered is valid but contains either consecutive repeated words, or more than
    # one character has been changed within a word, the function should return the list
    # enclosing the first invalid word surrounded by asterisks (*). The rest of the list should be
    # unchanged.
    # Repeated words:
        # >>> check_sequence(['cold', 'cord', 'cord', 'ward', 'warm'])
        # ['cold', 'cord', '*cord*', 'ward', 'warm']
    # More than one character changed within the word:
        # >>> check_sequence(['cold', 'calf', 'card', 'ward', 'warm'])
        # ['cold', '*calf*', 'card', 'ward', 'warm']
    # You are not expected to check if the letters make up an actual word.

def check_sequence(words:list[str]) -> list[str]:
    if not all(type(el) == str for el in words):
        raise ValueError("Invalid data type for the elements in the list.")

    if len(words) < 3:
        raise ValueError("The list must have 3 or more words to be valid.")
    
    COMMON_LENGTH = len(words[0])
    if not all(len(word) == COMMON_LENGTH for word in words):
        raise ValueError("The words are not all equivalent in length.")
    
    new_words = words[:]

    for i in range(len(words) - 1):
        current = words[i]
        next = words[i + 1]

        if current == next:
            new_words = words[:]
            new_words[i + 1] = "*" + current + "*"
            return new_words
        
        num_of_diff = 0
        new_word = ""
        for index in range(COMMON_LENGTH):
            if current[index] != next[index]:
                new_word += "*" + next[index] + "*"
                num_of_diff += 1
            else:
                new_word += next[index]
        
        if num_of_diff > 1:
            new_words = words[:]
            new_words[i + 1] = "*" + next + "*"
            return new_words

        new_words[i + 1] = new_word
    
    return new_words

normal = ['cold', 'cord', 'card', 'ward', 'warm']
repeated = ['cold', 'cord', 'cord', 'ward', 'warm']
morediff = ['cold', 'calf', 'card', 'ward', 'warm']
print(check_sequence(normal))
print(check_sequence(repeated))
print(check_sequence(morediff))