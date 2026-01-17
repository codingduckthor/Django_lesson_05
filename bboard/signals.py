# bboard/signals.py
from django.contrib.auth.signals import user_logged_in, user_logged_out
from django.dispatch import receiver
import logging

logger = logging.getLogger(__name__)

@receiver(user_logged_in)
def on_login(sender, request, user, **kwargs):
    logger.info(f"LOGIN: {user.username}")
    logger.info(f"Groups: {[g.name for g in user.groups.all()]}")
    logger.info(f"Is superuser: {user.is_superuser}")

@receiver(user_logged_out)
def on_logout(sender, request, user, **kwargs):
    logger.info(f"LOGOUT: {user.username}")

print("loaded")