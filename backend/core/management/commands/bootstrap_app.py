import os
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User, Group
class Command(BaseCommand):
    help = "Bootstrap groups and default users"
    def handle(self, *args, **options):
        for g in ["sales", "warehouse", "production"]:
            Group.objects.get_or_create(name=g)
        def ensure_user(email, password, is_superuser=False, groups=None):
            username = email
            user, created = User.objects.get_or_create(username=username, defaults={"email": email})
            if created or password:
                user.set_password(password)
            user.is_staff = True
            user.is_superuser = is_superuser
            user.save()
            if groups:
                user.groups.set([Group.objects.get(name=g) for g in groups])
            self.stdout.write(self.style.SUCCESS(f"Ensured user {email}"))
        ensure_user(os.getenv("ADMIN_EMAIL","admin@example.com"), os.getenv("ADMIN_PASSWORD","admin123"), True, ["sales","warehouse","production"])
        ensure_user(os.getenv("SALES_EMAIL","sales@example.com"), os.getenv("SALES_PASSWORD","sales123"), False, ["sales"])
        ensure_user(os.getenv("WAREHOUSE_EMAIL","warehouse@example.com"), os.getenv("WAREHOUSE_PASSWORD","warehouse123"), False, ["warehouse"])
        ensure_user(os.getenv("PRODUCTION_EMAIL","production@example.com"), os.getenv("PRODUCTION_PASSWORD","production123"), False, ["production"])
