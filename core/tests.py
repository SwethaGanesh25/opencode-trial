from django.test import TestCase
from django.urls import reverse

from .models import Task


class TaskModelTests(TestCase):
    def test_defaults_and_ordering(self):
        older = Task.objects.create(title='Older')
        newer = Task.objects.create(title='Newer')
        self.assertFalse(older.completed)
        self.assertIsNotNone(older.created_at)
        self.assertEqual(str(older), 'Older')
        self.assertEqual(list(Task.objects.all()), [newer, older])


class TaskViewTests(TestCase):
    def test_list_page_shows_empty_state(self):
        response = self.client.get(reverse('task_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'No tasks yet.')

    def test_add_task(self):
        response = self.client.post(reverse('task_list'), {'title': '  Buy milk  '})
        self.assertRedirects(response, reverse('task_list'))
        task = Task.objects.get()
        self.assertEqual(task.title, 'Buy milk')
        self.assertFalse(task.completed)
        self.assertContains(self.client.get(reverse('task_list')), 'Buy milk')

    def test_blank_title_does_not_create_task(self):
        response = self.client.post(reverse('task_list'), {'title': '   '})
        self.assertRedirects(response, reverse('task_list'))
        self.assertEqual(Task.objects.count(), 0)

    def test_toggle_task(self):
        task = Task.objects.create(title='Walk dog')
        url = reverse('task_toggle', args=[task.pk])
        self.assertRedirects(self.client.post(url), reverse('task_list'))
        task.refresh_from_db()
        self.assertTrue(task.completed)
        self.assertRedirects(self.client.post(url), reverse('task_list'))
        task.refresh_from_db()
        self.assertFalse(task.completed)

    def test_toggle_requires_post_and_missing_task_404(self):
        task = Task.objects.create(title='Walk dog')
        self.assertEqual(self.client.get(reverse('task_toggle', args=[task.pk])).status_code, 405)
        self.assertEqual(self.client.post(reverse('task_toggle', args=[9999])).status_code, 404)

    def test_delete_task(self):
        task = Task.objects.create(title='Old task')
        self.assertRedirects(self.client.post(reverse('task_delete', args=[task.pk])),
                             reverse('task_list'))
        self.assertEqual(Task.objects.count(), 0)

    def test_delete_requires_post_and_missing_task_404(self):
        task = Task.objects.create(title='Old task')
        self.assertEqual(self.client.get(reverse('task_delete', args=[task.pk])).status_code, 405)
        self.assertEqual(self.client.post(reverse('task_delete', args=[9999])).status_code, 404)
