# tests.py

from django.test import TestCase
from .models import Task

class TaskModelTest(TestCase):

    def setUp(self):
        self.task = Task.objects.create(
            title='Test Task',
            priority='Medium',
            completed=False
        )

    def test_task_creation(self):
        self.assertEqual(self.task.title, 'Test Task')
        self.assertEqual(self.task.priority, 'Medium')
        self.assertFalse(self.task.completed)

    def test_task_str(self):
        self.assertEqual(str(self.task), 'Test Task')

    def test_task_completion(self):
        self.task.completed = True
        self.task.save()
        self.assertTrue(self.task.completed)

class TaskViewTest(TestCase):

    def setUp(self):
        self.task = Task.objects.create(
            title='Test Task',
            priority='Medium',
            completed=False
        )

    def test_task_list_view(self):
        response = self.client.get('/tasks/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Task')

    def test_task_create_view(self):
        response = self.client.post('/tasks/add/', {
            'title': 'New Task',
            'priority': 'High',
            'completed': False
        })
        self.assertEqual(response.status_code, 302)  # Redirect after successful creation
        self.assertTrue(Task.objects.filter(title='New Task').exists())

    def test_task_delete_view(self):
        response = self.client.post(f'/tasks/delete/{self.task.id}/')
        self.assertEqual(response.status_code, 302)  # Redirect after successful deletion
        self.assertFalse(Task.objects.filter(id=self.task.id).exists())