from django.db import models

# Create your models here.
class Member(models.Model):
    name = models.CharField(max_length=100)
    tel = models.CharField(max_length=50)
    email = models.EmailField()
    point = models.IntegerField(default=1)
    address = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name + ' (' + str(self.point) + ')'