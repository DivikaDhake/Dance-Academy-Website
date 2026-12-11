from django.db import migrations, models


def seed(apps, schema_editor):
    Details = apps.get_model('students', 'AcademyDetails')
    Details.objects.get_or_create(pk=1, defaults={'pricing': 'Join StepZone Dance Academy today! We offer competitive pricing and special discounts for new members. Contact us for more details about our pricing and current offers.', 'address': '1234 Elite Dance Avenue, Premier City, USA', 'email': 'stepzonedance523@gmail.com'})
    Coach = apps.get_model('students', 'Coach')
    for name, phone, email in [
        ('John Anderson', '+1 234 567 8901', 'JohnAnderson45@gmail.com'),
        ('Michael Carter', '+1 234 567 8902', 'MichaelCarter82@gmail.com'),
        ('Durvesh Dhake', '+1 234 567 8903', 'durvesh@gmail.com'),
        ('Daniel Evans', '+1 234 567 8904', 'DanielEvans@gmail.com'),
        ('Emily Johnson', '+1 234 567 8905', 'vEmilyJohnson678@gmail.com'),
    ]:
        Coach.objects.create(name=name, phone=phone, email=email)


class Migration(migrations.Migration):
    dependencies = [('students', '0003_alter_student_age_alter_student_date_and_more')]
    operations = [
        migrations.CreateModel(name='AcademyDetails', fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('pricing', models.TextField(blank=True)), ('address', models.CharField(blank=True, max_length=250)), ('email', models.EmailField(blank=True, max_length=254)), ('phone', models.CharField(blank=True, max_length=40))]),
        migrations.CreateModel(name='Coach', fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('name', models.CharField(max_length=100)), ('phone', models.CharField(blank=True, max_length=40)), ('email', models.EmailField(blank=True, max_length=254))]),
        migrations.RunPython(seed, migrations.RunPython.noop),
    ]
