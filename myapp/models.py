from django.db import models
from django.utils.safestring import mark_safe


class menu(models.Model):
    nomi=models.CharField(max_length=100,null=True,blank=True)
    turi=models.CharField(max_length=100,null=True,blank=True)
    sana=models.DateField(null=True,blank=True)
    rasm=models.ImageField()

    def __str__(self):
        return self.nomi
    
    def imege_tag(self):
        return mark_safe('<img src="/mediafile/%s" width="100" height="100" />' % (self.imege))
    
    imege_tag.short_description='imege'