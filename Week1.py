#Task: Write a Python script to read a text file, clean it, and summarize word counts. 

import re
#Precompiling the regular expression 
CLEAN_PATTERN = re.compile(r"[^a-z\s]")

def load_and_clean_text(filepath):
    """
    Reads and cleans text in a single flow:
    - lowercase conversion
    - removal of digits and punctuation
    """
    with open(filepath, "r", encoding="utf-8") as file:
        text = file.read().lower()
        return CLEAN_PATTERN.sub("", text)

def calculate_word_frequency(text):
    #Calculates word frequency using an optimized dictionary approach
    frequency = {}
    for word in text.split():
        frequency[word] = frequency.get(word, 0) + 1
    return frequency

def display_summary(freq_dict, top_n=20):
    print(f"Total Words   : {sum(freq_dict.values())}")
    print(f"Unique Words : {len(freq_dict)}")
    print("\nTop Words:\n")

    for word, count in sorted(
        freq_dict.items(), key=lambda item: item[1], reverse=True
    )[:top_n]:
        print(f"{word:<15} {count}")


file_path = "Big.txt"
cleaned_text = load_and_clean_text(file_path)
word_frequency = calculate_word_frequency(cleaned_text)
display_summary(word_frequency)