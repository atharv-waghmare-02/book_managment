from django.shortcuts import render

# Create your views here.
from django.urls import reverse_lazy

from django.views.generic import (
    ListView,
    CreateView,
    UpdateView,
    DeleteView
)

from .models import Book


# Display all books
class BookListView(ListView):
    model = Book
    template_name = 'books/book_list.html'
    context_object_name = 'books'


# Create books
class BookCreateView(CreateView):
    model = Book
    fields = [
        'book_name',
        'author',
        'publisher',
        'year'
    ]
    template_name = 'books/book_form.html'
    success_url = reverse_lazy('book_list')


# Update book
class BookUpdateView(UpdateView):
    model = Book
    fields = [
        'book_name',
        'author',
        'publisher',
        'year'
    ]
    template_name = 'books/book_form.html'
    success_url = reverse_lazy('book_list')


# Delete book
class BookDeleteView(DeleteView):
    model = Book
    template_name = 'books/book_delete.html'
    success_url = reverse_lazy('book_list')

# Create your views here.
