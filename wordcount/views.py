from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    
    return render(request, 'home.html')

def count(request):
    full_text = request.GET['Fulltext']

    word_text = full_text.split()

    word_len = len(word_text)

    dictionary = {}
    for word in word_text:
        if word in dictionary:
            # Increase
            dictionary[word] +=1
        else:
            # Add to dictionary
            dictionary[word] =1
    
    content = {
        'text':full_text,
        'count_word':word_len,
        'count_dictionary':dictionary.items()
        }

    return render(request,'count.html',content)

def about(request):

    text="Hi, this is the first project for me on Django. I developed this in Oct 2021"

    return render(request,'about.html',{'text':text})