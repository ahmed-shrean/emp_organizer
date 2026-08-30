from django.db import models
from course.models import Catagory


class Trainee(models.Model):
	title = models.CharField(max_length=200)
	publisher = models.CharField(max_length=200)
	author = models.CharField(max_length=200)
	publish_date = models.DateField()
	catagory = models.ForeignKey(
		Catagory,
		on_delete=models.PROTECT,
		related_name='trainees',
	)

	class Meta:
		ordering = ['title']

	def __str__(self):
		return self.title
