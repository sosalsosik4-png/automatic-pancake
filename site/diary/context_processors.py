from .models import Notification

def global_ui(request):
    unread = 0
    if request.user.is_authenticated:
        unread = Notification.objects.filter(user=request.user, is_read=False).count()
    return {'global_unread_notifications': unread}
