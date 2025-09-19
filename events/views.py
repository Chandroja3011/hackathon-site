from django.shortcuts import render, redirect, get_object_or_404
from .models import Hackathon, Team, Project
from .forms import ProjectForm

# Project submission view
def project_submit(request, team_id):
    team = get_object_or_404(Team, id=team_id)

    if request.method == "POST":
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            project = form.save(commit=False)
            project.team = team
            project.save()
            return redirect('events:hackathon_detail', slug=team.hackathon.slug)
    else:
        form = ProjectForm()

    return render(request, "events/project_submit.html", {"form": form, "team": team})
