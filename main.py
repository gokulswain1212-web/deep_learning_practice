<<<<<<< HEAD
from NLP2 import (
    text_preprocessing,
    text_cleaning,
    remove_puntuation,
    remove_space
)

import nltk
nltk.download('stopwords')
from nltk.corpus import stopwords

stop_words = stopwords.words("english")
print(stop_words)

def remove_stopword(result4):
    stopword = [i for i in result4 if i.lower() not in stop_words]
    return stopword


with open("NLP_data2.txt",'r',encoding="utf-8") as f:
    text=f.read()
print("original text")
print(text)

result=text_preprocessing(text)
print("after text")
print("-"*50)

result2=text_cleaning(result)
print(result2)
print("="*100)

result3 = remove_puntuation(result2)
print(result3)
print("="*100)

result4 = remove_space(result3)
print("After space removal:")
print(result4)

result5 = remove_stopword(result4)
print("After stopword removal:")
print(result5)
=======
import re
import string
import nltk
from nltk.stem import PorterStemmer
from transformers import AutoTokenizer

with open("text_encoding_data.txt",'r',encoding='utf-8') as file:
    text=file.read()

print(text)
word = text.lower()
text_word = []

for i in word.split():
    if i:
        text_word.append(i)

print(text_word)
print("-"*100)
if text_word:
    new_word=set(text_word)
    print(new_word)

def stemming(new_word):
    stemmer = PorterStemmer()
    stem_word = []

    for i in new_word:
        stem = stemmer.stem(i)
        stem_word.append(stem)

    return stem_word
result = stemming(new_word)
print("original----",new_word)
print("-"*100)
print("after stemming",result)

def token_id(result):

    tokenizer = AutoTokenizer.from_pretrained(
        "bert-base-uncased"
    )

    text = " ".join(result)

    tokens = tokenizer.tokenize(text)

    ids = tokenizer.convert_tokens_to_ids(tokens)

    return tokens, ids


result2 = token_id(result)

print("Tokens:", result2[0])
print("Token IDs:", result2[1])
>>>>>>> b400018 (completed token id practice)

