from django.test import TestCase

from apps.m3u.models import M3UAccount


class CustomAccountRefreshTests(TestCase):
    def test_custom_account_has_no_scheduled_refresh(self):
        account = M3UAccount.get_custom_account()
        self.assertTrue(account.is_active)
        self.assertFalse(account.refresh_task.enabled)
        self.assertEqual(account.refresh_interval, 0)
