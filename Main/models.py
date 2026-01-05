from django.db import models

class Skill(models.Model):
    title = models.CharField(max_length=100)
    percentage = models.PositiveIntegerField() 

    def __str__(self):
        return f"{self.title} ({self.percentage}%)"
    


class About(models.Model):
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=150, blank=True)
    description = models.TextField()
    profile_image = models.ImageField(upload_to='about/', blank=True, null=True)

    def __str__(self):
        return self.name
    



class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    demo_link = models.URLField(blank=True, null=True)
    github_link = models.URLField(blank=True, null=True)
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title



class Experience(models.Model):
    title = models.CharField(max_length=200,null=True)
    company = models.CharField(max_length=200)
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.title} at {self.company}"



class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    message = models.TextField()
    sent_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.name}"
