from django.db import migrations
from django.db import models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ("meinberlin_kiezradar", "0008_searchprofile_source_kiezradar"),
    ]

    operations = [
        migrations.AlterField(
            model_name="searchprofile",
            name="source_kiezradar",
            field=models.OneToOneField(
                blank=True,
                help_text="The Kiez this search profile belongs to, if any.",
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                related_name="notification_search_profile",
                to="meinberlin_kiezradar.kiezradar",
            ),
        ),
        migrations.AddField(
            model_name="searchprofile",
            name="kiez_notification_created",
            field=models.BooleanField(
                default=False,
                help_text=(
                    "Whether this search profile was created automatically by "
                    "the Kiez notifications toggle."
                ),
            ),
        ),
    ]
