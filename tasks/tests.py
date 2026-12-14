from django.test import TestCase
from django.urls import reverse
from .models import Task


class TaskModelTests(TestCase):
    def test_create_task(self):
        task = Task.objects.create(title='Test task')
        self.assertEqual(task.status, 'pending')
        self.assertEqual(str(task), 'Test task')


class TaskViewTests(TestCase):
    def test_task_list_loads(self):
        response = self.client.get(reverse('task_list'))
        self.assertEqual(response.status_code, 200)

    def test_create_task_via_post(self):
        response = self.client.post(reverse('task_create'), {
            'title': 'New Task',
            'description': 'desc',
            'priority': 'high',
            'status': 'pending',
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Task.objects.filter(title='New Task').exists())
