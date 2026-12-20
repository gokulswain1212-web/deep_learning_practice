import re
import string


with open("NLP_data2.txt","r",encoding='utf-8') as file:
    text= file.read()
print(text)

print("-"*50)

sentence=text.lower()
print(sentence)

def text_preprocessing(sentence):
    new_text=[]
    for text in sentence:
        text=sentence.split()
        for i in text:
            i = re.sub(r'/d','',i)
            if i:
                new_text.append(i)
    return new_text
result=text_preprocessing(sentence)
print(result)

print("-"*50)

def text_cleaning(new_text):
    clean_text=[]
    for text1 in new_text:
        text1 = re.sub(r'\d+','',text1)
        if text1 :
            clean_text.append(text1)
    return clean_text
result1=text_cleaning(result)
print(result1)

print("-"*50)

def remove_puntuation(result1):
    clean = []
    for text3 in result1:
        text3 = text3.translate(str.maketrans("","",string.punctuation))
        if text3:
            clean.append(text3)
    return clean
result2=remove_puntuation(result1)
print(result2)

def remove_space(result2):
    clean_space=[]
    for text4 in result2:
        text4 = text4.strip()
        if text4:
            clean_space.append(text4)
    return clean_space
result3=remove_space(result2)
print(result3)

