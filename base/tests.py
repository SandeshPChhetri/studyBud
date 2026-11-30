from django.test import TestCase
from django.urls import reverse

from .models import Room, Topic, User


class PublicPagesTests(TestCase):
    def test_home_page_loads(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)

    def test_login_page_loads(self):
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)

    def test_topics_page_loads(self):
        response = self.client.get(reverse('topics'))
        self.assertEqual(response.status_code, 200)


class AuthTests(TestCase):
    def test_create_room_requires_login(self):
        response = self.client.get(reverse('create-room'))
        self.assertEqual(response.status_code, 302)
        self.assertIn('login', response.url)


class RoomModelTests(TestCase):
    def test_room_str_returns_name(self):
        user = User.objects.create_user(
            username='tester', email='tester@example.com', password='pass12345'
        )
        topic = Topic.objects.create(name='Python')
        room = Room.objects.create(host=user, topic=topic, name='Django Help')
        self.assertEqual(str(room), 'Django Help')
