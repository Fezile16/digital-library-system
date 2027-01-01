from django import forms
from .models import Book, Category


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ["name"]


class BookForm(forms.ModelForm):
    available_copies = forms.IntegerField(
        min_value=0,
        required=False,
        help_text="Leave blank to make all copies available.",
    )

    class Meta:
        model = Book
        fields = ["title", "author", "isbn", "category", "total_copies", "available_copies"]

    def clean(self):
        cleaned = super().clean()
        total = cleaned.get("total_copies")
        available = cleaned.get("available_copies")
        if total is not None:
            if available is None:
                cleaned["available_copies"] = total
            elif available > total:
                self.add_error(
                    "available_copies",
                    "Available copies cannot be more than total copies.",
                )
        return cleaned