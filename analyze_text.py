def text_analyzer(paragraph):
    paragraph = paragraph.lower()
    symbols = ",.!?;:\"'()[]{}"

    for i in symbols:
        paragraph = paragraph.replace(i, " ")

    words = []
    current_word = ""

    for ch in paragraph:
        if ch.isalpha():             
            current_word += ch
        else:
            if current_word != "":
                words.append(current_word)
                current_word = ""

    if current_word != "":            
        words.append(current_word)

    word_count = len(words)

    freq = {}
    for w in words:
        if w in freq:
            freq[w] += 1
        else:
            freq[w] = 1

    vowels_set = "aeiou"
    vowel_count = 0
    consonant_count = 0

    for ch in paragraph:
        if ch.isalpha():
            if ch in vowels_set:
                vowel_count += 1
            else:
                consonant_count += 1

    longest_word = words[0]
    shortest_word = words[0]

    for w in words:
        if len(w) > len(longest_word):
            longest_word = w
        if len(w) < len(shortest_word):
            shortest_word = w

    result = {
        "word_count": word_count,
        "word_frequency": freq,
        "vowels": vowel_count,
        "consonants": consonant_count,
        "longest_word": longest_word,
        "shortest_word": shortest_word
    }

    return result


text = input("Enter a paragraph: ")
output = text_analyzer(text)
print("\n Result: ")
print(output)
