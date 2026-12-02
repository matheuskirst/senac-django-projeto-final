from dotenv import load_dotenv
import os
load_dotenv()

from django.core.management import BaseCommand
from django.contrib.auth import get_user_model

class Command(BaseCommand):
    help = "Create a superuser admin to test the application. Use ADMIN_USERNAME and ADMIN_PASSWORD in your .env"

    def handle(self, *args, **options):
        ADMIN_USERNAME = os.getenv("ADMIN_USERNAME")
        print("Found Admin username")
        ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")
        print("Found Admin password")

        User = get_user_model()
        print("Found project user model")

        try:
            User.objects.get(username=ADMIN_USERNAME)
            print("Superuser already exists")
        except:
            print("Creating superuser")
            User.objects.create_superuser(username=ADMIN_USERNAME, password=ADMIN_PASSWORD)
