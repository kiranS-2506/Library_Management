from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import BookIssue, Book

@receiver(post_save, sender=BookIssue)
def update_book_quantity(sender, instance, created, **kwargs):
    book = instance.book

    if instance.is_issued and (not instance.is_returned):
        if book.quantity > 0:
            book.quantity -= 1
            book.save()

    if instance.is_returned:
        book.quantity += 1
        book.save()
