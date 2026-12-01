from motocare.utils.export import write_csv
class ExportReport:
    def __init__(self, jobs): self.jobs=jobs
    def jobs_csv(self, path):
        rows=[vars(job) for job in self.jobs.list()]
        return write_csv(path,['id','vehicle_id','complaint','status','mechanic_id','created_at','completed_at','delivered_at'],rows)
