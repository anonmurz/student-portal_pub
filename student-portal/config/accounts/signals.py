from django.contrib.auth.signals import user_logged_in
from django.dispatch import receiver
from django.contrib import messages
from django.utils import timezone
from homework.models import Homework, NotificationSettings

@receiver(user_logged_in)
def remind_deadlines(sender, request, user, **kwargs):
    try:
        settings = NotificationSettings.objects.get(user=user)
        days = settings.notify_before_days
    except NotificationSettings.DoesNotExist:
        days = 1  # значение по умолчанию

    # Находим задания, дедлайн которых попадает в интервал [сейчас, сейчас + days дней]
    now = timezone.now()
    threshold = now + timezone.timedelta(days=days)
    homeworks = Homework.objects.filter(
        user=user,
        is_completed=False,
        due_date__gte=now,
        due_date__lte=threshold
    ).order_by('due_date')

    if homeworks.exists():
        count = homeworks.count()
        messages.warning(request, f'⚠️ У вас {count} задани{"е" if count==1 else "я"} с дедлайном в ближайшие {days} дн.')