# Paste the code from views.py here
from django.shortcuts import render, redirect
from .models import Workout
from .forms import WorkoutForm


def workout_list(request):
    workouts = Workout.objects.all().order_by('-date')
    return render(
        request,
        "tracker/workout_list.html",
        {'workouts': workouts}
    )


def add_workout(request):
    if request.method == "POST":
        form = WorkoutForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('workout_list')
    else:
        form = WorkoutForm()

    return render(
        request,
        "tracker/add_workout.html",
        {'form': form}
    )