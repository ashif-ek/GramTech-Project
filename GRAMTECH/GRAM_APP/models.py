from django.db import models

# Create your models here.
class login_table(models.Model):
    usermame=models.CharField(max_length=50)
    password=models.CharField(max_length=50)
    type=models.CharField(max_length=50)

class area_table(models.Model):
    area_name = models.CharField(max_length=100)
    details = models.CharField(max_length=100)

class authority_table(models.Model):
    LOGIN=models.ForeignKey(login_table, on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    post=models.CharField(max_length=60)
    pin=models.BigIntegerField()
    phone=models.BigIntegerField()
    email=models.CharField(max_length=100)
    details = models.CharField(max_length=100)

class panchayath_table(models.Model):
    LOGIN=models.ForeignKey(login_table,on_delete=models.CASCADE)
    name=models.CharField(max_length=50)
    place=models.CharField(max_length=50)
    post=models.CharField(max_length=60)
    pin=models.CharField(max_length=70)
    phone=models.BigIntegerField()
    email=models.CharField(max_length=1000)
    website=models.CharField(max_length=1000)
    AREA=models.ForeignKey(area_table,on_delete=models.CASCADE)
    highauthority=models.ForeignKey(authority_table,on_delete=models.CASCADE)
    details = models.CharField(max_length=100)

class user_table(models.Model):
    LOGIN=models.ForeignKey(login_table, on_delete=models.CASCADE)
    image=models.FileField()
    name=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    post=models.CharField(max_length=60)
    pin=models.BigIntegerField()
    phone=models.BigIntegerField()
    email=models.CharField(max_length=100)
    PANCHAYATH=models.ForeignKey(panchayath_table, on_delete=models.CASCADE)

class issues_table(models.Model):
    USER=models.ForeignKey(user_table, on_delete=models.CASCADE)
    complaint=models.CharField(max_length=100)
    date=models.DateField()
    reply=models.CharField(max_length=100)

class rating_table(models.Model):
    FROM=models.ForeignKey(login_table, on_delete=models.CASCADE,related_name='From')
    TO=models.ForeignKey(login_table, on_delete=models.CASCADE,related_name='To')
    rating=models.FloatField()
    feedback=models.CharField(max_length=100)
    date=models.DateField()
    type=models.CharField(max_length=100)

class service_table(models.Model):
    PANCHAYATH=models.ForeignKey(panchayath_table, on_delete=models.CASCADE)
    service=models.CharField(max_length=500)
    details=models.CharField(max_length=100)
    date=models.DateField()
    status=models.CharField(max_length=100)

class servicerequest_table(models.Model):
    SERVICE=models.ForeignKey(service_table, on_delete=models.CASCADE)
    USER=models.ForeignKey(user_table, on_delete=models.CASCADE)
    request=models.CharField(max_length=100)
    date=models.DateField()
    status=models.CharField(max_length=100)

class emergencynumber_table(models.Model):
    PANCHAYATH=models.ForeignKey(panchayath_table, on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    number=models.BigIntegerField()
    details=models.CharField(max_length=100)

class notification_table(models.Model):
    PANCHAYATH=models.ForeignKey(panchayath_table, on_delete=models.CASCADE)
    notification=models.CharField(max_length=100)
    date=models.DateField()
    type=models.CharField(max_length=50)

class panchayathcomplaint_table(models.Model):
    complaint=models.CharField(max_length=100)
    user=models.ForeignKey(user_table, on_delete=models.CASCADE)
    date=models.DateField()
    panchayathreply=models.CharField(max_length=100)
    userreply=models.CharField(max_length=100)
    status=models.CharField(max_length=100)

class suggestion_table(models.Model):
    PANCHAYATH=models.ForeignKey(panchayath_table, on_delete=models.CASCADE)
    details=models.CharField(max_length=100)
    status=models.CharField(max_length=100)

class vote_table(models.Model):
    suggestions=models.ForeignKey(suggestion_table, on_delete=models.CASCADE)
    user=models.ForeignKey(user_table, on_delete=models.CASCADE)
    mark=models.CharField(max_length=100)
    date=models.DateField()

class file_upload_table(models.Model):
    USER = models.ForeignKey(user_table, on_delete=models.CASCADE)
    image = models.FileField()
    name = models.CharField(max_length=100)
    number = models.BigIntegerField()
    details = models.CharField(max_length=100)
    date=models.DateField()

class image_upload_table(models.Model):
    PANCHAYATH=models.ForeignKey(panchayath_table, on_delete=models.CASCADE)
    image=models.FileField()
    date=models.DateField()




