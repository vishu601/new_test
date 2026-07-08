from django.shortcuts import render  # Ensure this import is there
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Task
import json

# ---- YEH NAYA VIEW ADD KARO FOR HOME PAGE ----
def home(request):
    return render(request, 'tasks/index.html')

# Baaki pura task_list view bilkul pehle jaisa hi rahega...
@csrf_exempt
def task_list(request):
    if request.method == 'GET':
        tasks = Task.objects.all().values('id', 'title', 'description', 'completed')
        return JsonResponse(list(tasks), safe=False)
        
    elif request.method == 'POST':
        data = json.loads(request.body)
        task = Task.objects.create(
            title=data['title'],
            description=data.get('description', ''),
            completed=data.get('completed', False)
        )
        return JsonResponse({'id': task.id, 'message': 'Task ban gaya!'}, status=201)