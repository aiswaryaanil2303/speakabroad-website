from django.db import models
from django.utils.text import slugify

# Create your models here.

class BannerVideo(models.Model):
    video = models.FileField(upload_to='videos/')

    def __str__(self):
        return f"Banner Video {self.id}"
    

    class Meta:
        verbose_name = "Banner Video"
        verbose_name_plural = "Banner Videos"
    

class Language_courses(models.Model):
    image = models.ImageField(upload_to='images/')

    def __str__(self):
        return f"Language Course {self.id}"
    
    class Meta:
        verbose_name = "Language Course"
        verbose_name_plural = "Language Courses"
    

class Courses(models.Model):
    image = models.ImageField(upload_to='images/')
    country_choice = [
        ('India', 'India'),
        ('Abroad', 'Abroad'),
    ]
    country = models.CharField(max_length=20, choices=country_choice)
    Course_title = models.CharField(max_length=100)
    course1 = models.CharField(max_length=100,null=True, blank=True)
    course2 = models.CharField(max_length=100,null=True, blank=True)
    course3 = models.CharField(max_length=100,null=True, blank=True)
    course4 = models.CharField(max_length=100,null=True, blank=True)
    course5 = models.CharField(max_length=100,null=True, blank=True)
    course6 = models.CharField(max_length=100,null=True, blank=True)
    course7 = models.CharField(max_length=100,null=True, blank=True)
    course8 = models.CharField(max_length=100,null=True, blank=True)
    course9 = models.CharField(max_length=100,null=True, blank=True)
    course10 = models.CharField(max_length=100,null=True, blank=True)
    course11 = models.CharField(max_length=100,null=True, blank=True)
    course12 = models.CharField(max_length=100,null=True, blank=True)


    def __str__(self):
        return self.Course_title
    
    
    class Meta:
        verbose_name = "Course"
        verbose_name_plural = "Courses"


class FAQ(models.Model):
    question = models.CharField(max_length=200)
    answer = models.TextField()

    def __str__(self):
        return self.question
    
    class Meta:
        verbose_name = "FAQ"
        verbose_name_plural = "FAQs"
    


class Testimonial(models.Model):
    image = models.ImageField(upload_to='images/',null=True, blank=True)
    rating = models.IntegerField()
    name = models.CharField(max_length=100)
    feedback = models.TextField()
    studied_at = models.CharField(max_length=100)

    def __str__(self):
        return f"Testimonial by {self.name} Studied at ({self.studied_at})"
    
    class Meta:
        verbose_name = "Testimonial"
        verbose_name_plural = "Testimonials"


class Graduate(models.Model):
    image = models.ImageField(upload_to='images/')
    name = models.CharField(max_length=100)
    university = models.CharField(max_length=200)
    course = models.CharField(max_length=200)
    country = models.CharField(max_length=100,null=True, blank=True)
    choice = [
        ('India', 'India'),
        ('Abroad', 'Abroad'),
    ]
    studied_at = models.CharField(max_length=20, choices=choice)

    def __str__(self):
        return f"Graduate {self.name} Studied at ({self.studied_at})"
    

    class Meta:
        verbose_name = "Graduate"
        verbose_name_plural = "Graduates"
    
    

class CEO(models.Model):
    image = models.ImageField(upload_to='images/')
 
    def __str__(self):
        return f"CEO Image: {self.id}"
    
    class Meta:
        verbose_name = "CEO"
        verbose_name_plural = "CEOs"
    
class COO(models.Model):
    image = models.ImageField(upload_to='images/')
 
    def __str__(self):
        return f"COO Image: {self.id}"
    
    class Meta:
        verbose_name = "COO"
        verbose_name_plural = "COOs"
    

class Country(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='countries/')

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Country"
        verbose_name_plural = "Countries"
    
    
class Destination(models.Model):
    
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='destinations/')
    country_choice = [
        ('India', 'India'),
        ('Abroad', 'Abroad'),
    ]
    country = models.CharField(max_length=20, choices=country_choice)

    highlight1 = models.CharField(max_length=200, blank=True, null=True)
    highlight2 = models.CharField(max_length=200, blank=True, null=True)
    highlight3 = models.CharField(max_length=200, blank=True, null=True)
    highlight4 = models.CharField(max_length=200, blank=True, null=True)
    highlight5 = models.CharField(max_length=200, blank=True, null=True)

    def __str__(self):
        return f"{self.title} ({self.country})"
    
    class Meta:
        verbose_name = "Destination"
        verbose_name_plural = "Destinations"


class University(models.Model):
    country_choice = [
        ('India', 'India'),
        ('Abroad', 'Abroad'),
    ]
    country = models.CharField(max_length=20, choices=country_choice,null=True, blank=True)
    image = models.ImageField(upload_to='universities/')
 

    def __str__(self):
        return f"University Image: {self.id}"
    
    class Meta:
        verbose_name = "University"
        verbose_name_plural = "Universities"


class Blog(models.Model):
    image = models.ImageField(upload_to='blogs/', null=True, blank=True, verbose_name="Featured Image")
    title = models.CharField(max_length=255, verbose_name="Blog Title")
    description = models.TextField(verbose_name="Overview / Lead Paragraph", help_text="Short introduction paragraph summarizing the article.")

    # Section 1 (Plain text fields for clients)
    section_1_title = models.CharField(max_length=255, null=True, blank=True, verbose_name="Section 1 Title")
    section_1_content = models.TextField(null=True, blank=True, verbose_name="Section 1 Content", help_text="Main content for Section 1 (plain text).")
    
    # Key Highlights / Stats for Section 1 (Optional)
    stat_1_value = models.CharField(max_length=50, null=True, blank=True, verbose_name="Stat 1 Value (e.g. 130+)")
    stat_1_label = models.CharField(max_length=100, null=True, blank=True, verbose_name="Stat 1 Label (e.g. Nationalities)")
    stat_2_value = models.CharField(max_length=50, null=True, blank=True, verbose_name="Stat 2 Value (e.g. 100%)")
    stat_2_label = models.CharField(max_length=100, null=True, blank=True, verbose_name="Stat 2 Label (e.g. English-Taught)")
    stat_3_value = models.CharField(max_length=50, null=True, blank=True, verbose_name="Stat 3 Value (e.g. EU Standard)")
    stat_3_label = models.CharField(max_length=100, null=True, blank=True, verbose_name="Stat 3 Label (e.g. Recognized Worldwide)")

    # Section 2 (Plain text fields for clients)
    section_2_title = models.CharField(max_length=255, null=True, blank=True, verbose_name="Section 2 Title")
    section_2_content = models.TextField(null=True, blank=True, verbose_name="Section 2 Content", help_text="Main content for Section 2 (plain text).")
    key_takeaway = models.TextField(null=True, blank=True, verbose_name="Key Takeaway / Advisor Tip", help_text="Optional key takeaway or counselor tip.")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Blog"
        verbose_name_plural = "Blogs"



class OfficeSpace(models.Model):
    image = models.ImageField(upload_to="office_spaces/")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Office Space Image {self.id}"

    class Meta:
        verbose_name = "Office Space"
        verbose_name_plural = "Office Spaces"
        ordering = ["-id"]
