# def get_frequency(str):
#     words = str.split()

#     fre = {}
#     for w in words:
#         if w in fre:
#             fre[w] = fre[w] + 1
#         else: fre[w] = 1
    
#     return fre

# def get_frequency(text):
#     fre = {}
#     for w in text.split():
#         fre[w] = fre.get(w, 0) + 1
#     return fre

from collections import Counter

def get_frequency(text):
    return dict(Counter(text.split()))

print(get_frequency("hello world this is hello world world"))