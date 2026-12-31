from django.contrib import admin
from .models import BlogEntries
from .models import TrusteesEntries

admin.site.register(BlogEntries)
admin.site.register(TrusteesEntries)
