
import re

with open("NLP_data.txt", "r", encoding="utf-8") as file:
    text = file.read()

print("Original Text:")
print(text)
print("-" * 50)

# Step 1: Tokenization
text = text.split()
print("Tokenized Text:")
print(text)
print("-" * 50)

# Step 2: Remove digits
sentence = []

for text1 in text:
    text1 = re.sub(r'\d', '', text1)
    sentence.append(text1)

print("After Removing Digits:")
print(sentence)
print("-" * 50)

# Step 3: Remove Special Characters
def text_preprocessing(sentence):
    text_sentence = []

    for i in sentence:
        text = re.sub(r"[^\w\s]", "", i)
        text_sentence.append(text)

    return text_sentence

result = text_preprocessing(sentence)

print("Final Preprocessed Text:")
print(result)
