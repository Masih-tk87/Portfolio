
from django.db import models
from django_jalali.db import models as jmodels
from django.contrib.auth.models import User

# Create your models here.




# Create your models here.

class Categories(models.Model):
    category = models.CharField(max_length=70)

    def __str__(self):
        return self.category


class Posts(models.Model):
    title = models.CharField(max_length=70)
    author = models.CharField(max_length=30)
    date_publish = models.DateField()
    short_description = models.CharField(max_length=150)
    content = models.TextField()
    view = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to="media/",null=True,blank=True)
    category = models.ForeignKey(Categories,on_delete=models.CASCADE)
    slug = models.SlugField(unique=True,blank=True,null=True)

    def __str__(self):
        return f"{self.title} => {self.author}"
        

class Comment(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    text = models.TextField()
    created = jmodels.jDateField(auto_now=True)

    def __str__(self):
        return f""
