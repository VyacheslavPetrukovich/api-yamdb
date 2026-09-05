from django.db.models import Avg
from django.db.models.signals import post_delete, post_save
from django.dispatch import receiver

from .models import Review


@receiver(post_save, sender=Review)
@receiver(post_delete, sender=Review)
def update_title_rating(sender, instance, **kwargs):
    """Обновляет рейтинг произведения при сохранении/удалении отзыва"""
    title = instance.title
    avg_rating = title.reviews.aggregate(Avg('score'))['score__avg']

    if avg_rating is not None:
        title.rating = round(avg_rating)
    else:
        title.rating = None

    title.save(update_fields=['rating'])
