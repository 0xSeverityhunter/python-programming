def reverse(sentence):
    # this is a function that reverses the order of words in a sentence
    words = sentence.split()  # split the sentence into words
    reversed_words = words[::-1]  # reverse the list of words
    reversed_sentence = ' '.join(reversed_words)  # join the reversed words into a

    return reversed_sentence


