from django.db import models

# Create your models here.

class Tag(models.Model):
	 name= models.CharField(max_length=200)
	 gamer= models.CharField(max_length=200)

	 

class Post(models.Model):
	headling=models.CharField(max_length=200)
	sub_headline =models.CharField(max_length=200, null=True , blank=True)
	body=models.TextField(null=True,blank=True)
	created =models.DateTimeField(auto_now_add=True)
	active=models.BooleanField(default=False)
	featured=models.BooleanField(default=False)

	def __str__(self):
		return self.headline