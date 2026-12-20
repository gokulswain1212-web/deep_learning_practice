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

