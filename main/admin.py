from django.contrib import admin
from main.models import Book, Comment


class BookAdmin(admin.ModelAdmin):
    list_display = ["id", "title", "created_at", "updated_at"]


admin.site.register(Book, BookAdmin)
admin.site.register(Comment)