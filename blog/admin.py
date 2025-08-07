from django.contrib import admin
from .models import Category, Post

admin.site.register(Category)
admin.site.register(Post)


# @admin.register(Post)
# class PostAdmin(admin.ModelAdmin):
#     list_display = ('title', 'category', 'published_date')
#     search_fields = ('title', 'content')
#     list_filter = ('category',)
