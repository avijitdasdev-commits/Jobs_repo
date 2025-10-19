
import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE','AvijitJobsProject.settings')
import django
django.setup()
from faker import Faker
from random import *
from testapp.models import Hydjobs,Bangjobs,Punejobs
fake = Faker()
def phonenumbergen():
    d1 = randint(6, 9) # first digit: 6–9
    num = '' + str(d1)  # start the number as a string
    for i in range(9):  # add 9 more digits
        num += str(randint(0, 9))
    return int(num)  # convert to int
for i in range(30):
    print(phonenumbergen())

def populate(n):
    for i in range(n):
        #['date','company','title','eligibility','address','email','phoneno']
        fdate = fake.date()
        fcompany = fake.company()
        ftitle = fake.title()
        feligibility = fake.eligibility()
        faddress = fake.address()
        femail = fake.email()
        fphoneno = fake.phonenumbergen()
        # insert this data
        Hydjobs.objects.get_or_create(date=fdate,company=fcompany,title=ftitle,eligibility = feligibility,address=faddress,email=femail,phonenumbergen=fphoneno)
        Bangjobs.objects.get_or_create(date=fdate, company=fcompany, title=ftitle, eligibility=feligibility,address=faddress, email=femail, phonenumbergen=fphoneno)
        Punejobs.objects.get_or_create(date=fdate, company=fcompany, title=ftitle, eligibility=feligibility,address=faddress, email=femail, phonenumbergen=fphoneno)

n = int(input("Enter How Many Number Of Employee You Want: "))
populate(n)
print(f'{n} Record Inserted Successfully....')

