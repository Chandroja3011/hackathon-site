from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify
from django.urls import reverse

# Hackathon event
class Hackathon(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField()
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    location = models.CharField(max_length=255, blank=True)
    capacity = models.PositiveIntegerField(null=True, blank=True)
    cover_image = models.ImageField(upload_to='hackathon_covers/', null=True, blank=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_hackathons')
    created_at = models.DateTimeField(auto_now_add=True)
    is_published = models.BooleanField(default=False)

    # Automatically generate slug from title
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('events:hackathon_detail', kwargs={'slug': self.slug})

    def __str__(self):
        return self.title


# Team inside a hackathon
class Team(models.Model):
    name = models.CharField(max_length=100)
    hackathon = models.ForeignKey(Hackathon, on_delete=models.CASCADE, related_name='teams')
    leader = models.ForeignKey(User, on_delete=models.CASCADE, related_name='led_teams')
    members = models.ManyToManyField(User, related_name='teams', blank=True)
    max_size = models.PositiveIntegerField(default=4)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.hackathon.title}"


# Project submission
class Project(models.Model):
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='projects')
    title = models.CharField(max_length=200)
    description = models.TextField()
    repo_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)
    attachment = models.FileField(upload_to='submissions/', null=True, blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.team.name})"


# Judge scores for projects
class Score(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='scores')
    judge = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'is_staff': True})
    creativity = models.PositiveIntegerField(default=0)
    usability = models.PositiveIntegerField(default=0)
    technical = models.PositiveIntegerField(default=0)
    comments = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def total(self):
        return self.creativity + self.usability + self.technical

    def __str__(self):
        return f"Score by {self.judge} for {self.project}"
