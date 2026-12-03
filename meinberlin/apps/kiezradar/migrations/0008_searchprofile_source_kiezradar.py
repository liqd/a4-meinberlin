from django.db import migrations
from django.db import models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ("meinberlin_kiezradar", "0007_alter_projectstatus_status"),
    ]

    operations = [
        migrations.AddField(
            model_name="searchprofile",
            name="source_kiezradar",
            field=models.OneToOneField(
                blank=True,
                help_text=(
                    "The Kiez this search profile was automatically created "
                    "for, if any."
                ),
                null=True,
                on_delete=django.db.models.deletion.CASCADE,
                related_name="notification_search_profile",
                to="meinberlin_kiezradar.kiezradar",
            ),
        ),
    ]
