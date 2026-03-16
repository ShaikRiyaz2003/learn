from django.contrib import admin
from . import models
class NotesAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at', 'likes')

admin.site.register(models.Note, NotesAdmin)

