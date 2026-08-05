from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from .models import Application


class ApplicationAPITestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user1 = User.objects.create_user(username="testuser1", password="testpass123")
        self.user2 = User.objects.create_user(username="testuser2", password="testpass123")

        self.app1 = Application.objects.create(
            user=self.user1,
            company_name="Company A",
            role_title="Backend Developer",
            status="applied",
            applied_date="2026-08-01",
        )
        self.app2 = Application.objects.create(
            user=self.user2,
            company_name="Company B",
            role_title="QA Engineer",
            status="interview",
            applied_date="2026-08-02",
        )

    def test_unauthenticated_access_denied(self):
        """API should reject requests with no login."""
        response = self.client.get("/api/applications/")
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_authenticated_user_sees_only_own_applications(self):
        """Core data isolation test — user1 should never see user2's data."""
        self.client.force_authenticate(user=self.user1)
        response = self.client.get("/api/applications/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        companies = [item["company_name"] for item in response.data]
        self.assertIn("Company A", companies)
        self.assertNotIn("Company B", companies)

    def test_create_application(self):
        self.client.force_authenticate(user=self.user1)
        payload = {
            "company_name": "New Test Co",
            "role_title": "QA Automation Engineer",
            "status": "applied",
            "applied_date": "2026-08-05",
        }
        response = self.client.post("/api/applications/", payload)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Application.objects.filter(company_name="New Test Co").count(), 1)

    def test_create_application_auto_assigns_logged_in_user(self):
        self.client.force_authenticate(user=self.user1)
        payload = {
            "company_name": "Auto Assign Co",
            "role_title": "Tester",
            "status": "applied",
            "applied_date": "2026-08-05",
        }
        self.client.post("/api/applications/", payload)
        created = Application.objects.get(company_name="Auto Assign Co")
        self.assertEqual(created.user, self.user1)

    def test_update_own_application(self):
        self.client.force_authenticate(user=self.user1)
        response = self.client.patch(f"/api/applications/{self.app1.id}/", {"status": "interview"})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.app1.refresh_from_db()
        self.assertEqual(self.app1.status, "interview")

    def test_cannot_update_other_users_application(self):
        """user1 should not be able to edit user2's application."""
        self.client.force_authenticate(user=self.user1)
        response = self.client.patch(f"/api/applications/{self.app2.id}/", {"status": "rejected"})
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_delete_own_application(self):
        self.client.force_authenticate(user=self.user1)
        response = self.client.delete(f"/api/applications/{self.app1.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Application.objects.filter(id=self.app1.id).exists())

    def test_cannot_delete_other_users_application(self):
        self.client.force_authenticate(user=self.user1)
        response = self.client.delete(f"/api/applications/{self.app2.id}/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertTrue(Application.objects.filter(id=self.app2.id).exists())