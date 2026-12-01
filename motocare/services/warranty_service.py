from motocare.domain.warranty import Warranty
from motocare.core.validators import nonnegative,required
from motocare.core.enums import JobStatus
from motocare.core.exceptions import InvalidStateError
class WarrantyService:
    def __init__(self, repo, jobs, ids): self.repo,self.jobs,self.ids=repo,jobs,ids
    def issue(self, job_id, days, notes):
        job=self.jobs.get(job_id)
        if job.status not in (JobStatus.COMPLETED.value,JobStatus.DELIVERED.value): raise InvalidStateError('Job is not complete')
        days=nonnegative(days,'Coverage days')
        if days==0: raise ValueError('Coverage days must be positive')
        return self.repo.add(Warranty(self.ids.new('WAR'),job_id,days,required(notes,'Notes')))
