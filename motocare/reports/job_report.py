from collections import Counter
class JobReport:
    def __init__(self, jobs): self.jobs=jobs
    def by_status(self):
        statuses = {'OPEN': 0,'IN_PROGRESS': 0,'COMPLETED': 0,'DELIVERED': 0}
        statuses.update(Counter(j.status for j in self.jobs.list()))
        return statuses
