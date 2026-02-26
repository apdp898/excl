from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='MergeSession',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('file1_name', models.CharField(max_length=255)),
                ('file2_name', models.CharField(max_length=255)),
                ('column_used', models.CharField(max_length=255)),
                ('total_rows_file1', models.IntegerField(default=0)),
                ('total_rows_file2', models.IntegerField(default=0)),
                ('common_rows', models.IntegerField(default=0)),
                ('output_file', models.FileField(blank=True, null=True, upload_to='outputs/')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={
                'ordering': ['-created_at'],
            },
        ),
    ]
