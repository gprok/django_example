from django.db import models


class Skill(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Person(models.Model):
    name = models.CharField(max_length=100)
    skills = models.ManyToManyField(Skill)

    class Meta:
            ordering = ["name"]
    
    def __str__(self):
        return self.name
