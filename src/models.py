from django.db import models
from datetime import datetime

# Create your models here.

class BlogEntries(models.Model):
    blog_title = models.CharField(max_length=200)
    blog_content = models.TextField()
    blog_image = models.ImageField(null=True, blank=True, upload_to='images/')
    blog_author = models.CharField(max_length=200)
    blog_email = models.EmailField(null=True, blank=True)
    blog_unit = models.IntegerField()
    blog_created = models.DateTimeField(default=datetime.now)
    blog_approved =models.BooleanField(default=False)

def __str__(self):
    return self.title
