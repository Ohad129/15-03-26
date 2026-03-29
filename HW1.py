def group_words_by_length(words: list) -> dict:
    '''

    :param words: list of words
    :return: dict { <length>: [list of words with that length] }
    '''
    words_groups = {}
    for i in words:
        if len(i) not in words_groups:
            words_groups[len(i)] = []
        words_groups[len(i)].append(i)
    return words_groups

words = ["apple","banana","kiwi","grape","melon","pear"]
print(group_words_by_length(words))