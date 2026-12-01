"""Service job workflow enforces a strict state machine."""
from motocare.core.enums import JobStatus
from motocare.core.exceptions import InvalidStateError
from motocare.core.validators import required, nonnegative
from motocare.core.transaction import transaction
from motocare.domain.job import ServiceJob
class JobService:
    def __init__(self, repo, vehicles, mechanics, catalog, inventory, ids, clock, bus):
        self.repo,self.vehicles,self.mechanics,self.catalog,self.inventory,self.ids,self.clock,self.bus = repo,vehicles,mechanics,catalog,inventory,ids,clock,bus
    def open(self, vehicle_id, complaint):
        vehicle = self.vehicles.get(vehicle_id)
        job = self.repo.add(ServiceJob(self.ids.new('JOB'),vehicle.id,required(complaint,'Complaint'),created_at=self.clock.now()))
        self.bus.publish('audit', {'action':'JOB_OPENED','entity_id':job.id})
        return job
    def assign(self, job_id, mechanic_id):
        job = self.repo.get(job_id)
        if job.status not in (JobStatus.OPEN.value, JobStatus.IN_PROGRESS.value): raise InvalidStateError('Job is no longer active')
        mechanic = self.mechanics.get(mechanic_id)
        if not mechanic.active: raise InvalidStateError('Mechanic is inactive')
        job.mechanic_id = mechanic.id; job.status = JobStatus.IN_PROGRESS.value
        return self.repo.save(job)
    def add_service(self, job_id, service_id):
        job = self.repo.get(job_id)
        if job.status not in (JobStatus.OPEN.value, JobStatus.IN_PROGRESS.value): raise InvalidStateError('Cannot change a completed job')
        service = self.catalog.get(service_id)
        if service.id in job.service_ids: raise ValueError('Service already added')
        job.service_ids.append(service.id)
        return self.repo.save(job)
    def add_part(self, job_id, part_id, quantity):
        with transaction():
            job = self.repo.get(job_id)
            if job.status not in (JobStatus.OPEN.value, JobStatus.IN_PROGRESS.value): raise InvalidStateError('Cannot change a completed job')
            qty = nonnegative(quantity,'Quantity')
            if qty < 1: raise ValueError('Quantity must be positive')
            # Reserve stock only at completion, not while building the estimate.
            part = self.inventory.repo.get(part_id)
            current = job.parts.get(part.id,0)
            self.inventory.check(part.id, current + qty)
            job.parts[part.id] = current + qty
            return self.repo.save(job)
    def complete(self, job_id):
        with transaction():
            job = self.repo.get(job_id)
            if job.status != JobStatus.IN_PROGRESS.value: raise InvalidStateError('Assign an active mechanic first')
            if not job.service_ids and not job.parts: raise InvalidStateError('Add service or parts before completion')
            # Validate ALL stock quantities before making any write.
            for part_id,qty in job.parts.items(): self.inventory.check(part_id,qty)
            # Commit inventory updates (single-process educational semantics).
            for part_id,qty in job.parts.items():
                part=self.inventory.repo.get(part_id); part.stock-=qty; self.inventory.repo.save(part)
            job.status=JobStatus.COMPLETED.value; job.completed_at=self.clock.now(); self.repo.save(job)
            self.bus.publish('audit', {'action':'JOB_COMPLETED','entity_id':job.id})
            return job
    def deliver(self, job_id):
        job=self.repo.get(job_id)
        if job.status != JobStatus.COMPLETED.value: raise InvalidStateError('Job must be completed before delivery')
        job.status=JobStatus.DELIVERED.value; job.delivered_at=self.clock.now(); return self.repo.save(job)
