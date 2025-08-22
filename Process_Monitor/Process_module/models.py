from django.db import models

# Create your models here.

class UserDetails(models.Model):
    id = models.AutoField(primary_key=True)
    user_name = models.CharField(max_length=70,default='')

    def __str__(self):
        return self.user_name

class ProcessesDetails(models.Model):
    PID = models.IntegerField(primary_key=True,null=False,blank=False)
    Name = models.CharField(max_length=150)
    Memory_Usage = models.FloatField(default=0.00, db_column="Memory Usage (MB)")
    CPU_Usage = models.FloatField(default=0.00,db_column="CPU Usage (%%)")
    usr_name = models.ForeignKey(UserDetails,on_delete=models.CASCADE)

    def __str__(self):
        return self.Name