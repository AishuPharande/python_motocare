from motocare.domain.notification import Notification
class NotificationService:
    def __init__(self, repo, ids, clock): self.repo,self.ids,self.clock=repo,ids,clock
    def record(self, customer_id, message):
        return self.repo.add(Notification(self.ids.new('NOT'),customer_id,message,self.clock.now()))
