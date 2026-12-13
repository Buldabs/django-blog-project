
from django.contrib import admin
from django.contrib.auth import get_user_model


from .models import Category, Location, Post

User = get_user_model()

# admin.site.unregister(User)

admin.site.site_header = "Управление блогом"
admin.site.site_title = "Блог"
admin.site.index_title = "Добро пожаловать в блог"


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'is_published', 'created_at')
    list_editable = ('is_published',)
    search_fields = ('title', 'slug')


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_published', 'created_at')
    list_editable = ('is_published',)
    search_fields = ('name',)


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'author', 'pub_date', 'is_published')
    list_editable = ('is_published',)
    list_filter = ('category', 'location', 'is_published')
    search_fields = ('title', 'text')
