import re
import string
import nltk
from nltk.stem import PorterStemmer

with open("text_data.txt",'r',encoding='utf-8') as file:
    text=file.read()

print(text)
print("-"*100)
def data(text):
    data = text.split()
    return data
result = data(text)
print(result)
print("-"*100)

stemmer = PorterStemmer()
def stemming_text(result):
    stemming_data = []
    for text_data in result:
        stemmed_word = stemmer.stem(text_data)
        if stemmed_word:
            stemming_data.append(stemmed_word)
    return stemming_data
result2 = stemming_text(result)
print(result2)






