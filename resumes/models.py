from django.db import models

class Resume(models.Model):
    full_name = models.CharField(max_length=255, default='Anonymous')

    name = models.CharField(max_length=100, default='No Name Provided')
    email = models.EmailField(default='placeholder@example.com')
    phone = models.CharField(max_length=15, default='000-000-0000')
    
    # Skills
    skill1 = models.CharField(max_length=100, default='No skill')
    skill2 = models.CharField(max_length=100, default='No skill')
    skill3 = models.CharField(max_length=100, default='No skill')
    skill4 = models.CharField(max_length=100, default='No skill')
    
    # Education
    university = models.CharField(max_length=255, default='No University')
    degree = models.CharField(max_length=100, default='Not provided')
    graduation_year = models.CharField(max_length=4, default='2020')
    
    # Job Experience
    job_title = models.CharField(max_length=100, default='No Job Title')
    company = models.CharField(max_length=100, default='Unknown')
    duration = models.CharField(max_length=100, default='Not provided')
    responsibilities = models.TextField(default='No responsibilities assigned.')
    
    # Personal Information
    experience = models.TextField(default='No experience listed')
    education = models.TextField(default='No education listed')
    personal_statement = models.TextField(default='')
    languages = models.TextField(default='')  # Languages known
    hobbies = models.TextField(default='')  # Hobbies
    certifications = models.TextField(default='')  # Certifications
    references = models.TextField(default='')  # References

    def __str__(self):
        return self.name
