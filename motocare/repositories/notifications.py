from motocare.repositories.base import Repository
from motocare.domain.notification import Notification
class NotificationRepository(Repository):
    collection = 'notifications'
    model = Notification
