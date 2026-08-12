from django.db import models

# Create your models here.
class Category_model(models.Model):
    category=models.CharField(max_length=100)
    slug=models.SlugField()
    description=models.TextField()
    cat_image=models.ImageField(upload_to='category_image/')

    def __str__(self):
        return self.category
    