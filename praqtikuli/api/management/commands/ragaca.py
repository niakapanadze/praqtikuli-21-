from django.core.management.base import BaseCommand
from api.models import Item

class Command(BaseCommand):
    def handle(self, *args, **options):
        expensive = Item.objects.expensive_items()
        cheap = Item.objects.cheap_items()
        for item in expensive:
            print(f"{item.name} - {item.price}")
        for item in cheap:
            print(f"{item.name} - {item.price}")