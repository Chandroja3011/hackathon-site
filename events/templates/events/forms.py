from django import forms
from .models import Team, Project, Score

# Form for creating/joining a team
class TeamForm(forms.ModelForm):
    class Meta:
        model = Team
        fields = ['name', 'max_size']

# Form for submitting a project
class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['title', 'description', 'repo_url', 'live_url', 'attachment']

# Form for judges to score projects
class ScoreForm(forms.ModelForm):
    class Meta:
        model = Score
        fields = ['creativity', 'usability', 'technical', 'comments']
