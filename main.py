"""Run: python main.py | python main.py --demo | python main.py --seed"""
import argparse
from motocare.bootstrap import App
from motocare.core.logging_setup import setup_logging
from motocare.ui.console import Console

def demonstration(app):
    app.seed_service.seed()
    v=app.vehicles.list()[0]
    mechanic=app.mechanics.list()[0]
    service=app.catalog.list()[0]
    part=app.parts.list()[0]
    job=app.job_service.open(v.id,'Periodic maintenance and oil replacement')
    app.job_service.assign(job.id,mechanic.id)
    app.job_service.add_service(job.id,service.id)
    app.job_service.add_part(job.id,part.id,1)
    print('Estimate:',app.pricing.estimate(app.jobs.get(job.id)))
    app.job_service.complete(job.id)
    invoice=app.invoice_service.create(job.id)
    payment=app.payment_service.collect(invoice.id,invoice.total,'UPI')
    app.job_service.deliver(job.id)
    print('Completed workflow:',job.id,'Invoice:',invoice.id,'Payment:',payment.id)
    print('Dashboard:',app.dashboard.metrics())

def main():
    parser=argparse.ArgumentParser(description='MotoCare service center management system')
    parser.add_argument('--seed',action='store_true',help='Create example master data')
    parser.add_argument('--demo',action='store_true',help='Run end-to-end demo transaction')
    parser.add_argument('--data-dir',help='Override JSON data directory')
    args=parser.parse_args()
    setup_logging()
    app=App(args.data_dir)
    if args.demo: demonstration(app)
    elif args.seed: print('Sample data created.' if app.seed_service.seed() else 'Sample data already present.')
    else: Console(app).run()
if __name__=='__main__': 
    main()
