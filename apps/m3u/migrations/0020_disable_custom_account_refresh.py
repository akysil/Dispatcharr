from django.db import migrations
from django.utils import timezone


def disable_custom_account_refresh(apps, schema_editor):
    M3UAccount = apps.get_model("m3u", "M3UAccount")
    PeriodicTask = apps.get_model("django_celery_beat", "PeriodicTask")
    PeriodicTasks = apps.get_model("django_celery_beat", "PeriodicTasks")

    custom = M3UAccount.objects.filter(name="custom", locked=True)
    custom.update(refresh_interval=0)
    if PeriodicTask.objects.filter(
        pk__in=custom.values("refresh_task_id"), enabled=True
    ).update(enabled=False, last_run_at=None):
        PeriodicTasks.objects.update_or_create(
            ident=1, defaults={"last_update": timezone.now()}
        )


class Migration(migrations.Migration):
    dependencies = [
        ("m3u", "0019_m3uaccountprofile_exp_date"),
    ]

    operations = [
        migrations.RunPython(disable_custom_account_refresh, migrations.RunPython.noop),
    ]
