"""Console adapter: business logic remains in services and can be reused by a web API."""
from decimal import Decimal
from motocare.ui.menus import MENU
from motocare.ui.prompts import ask
from motocare.utils.formatting import table
from motocare.core.money import display
from motocare.core.exceptions import MotoCareError, ValidationError
from motocare.reports.revenue_report import RevenueReport
from motocare.reports.job_report import JobReport
from motocare.reports.export_report import ExportReport
from motocare.utils.dates import parse_schedule

class Console:
    def __init__(self, app): self.a=app
    def print_table(self, headers, entries): 
        #print('>>>>>>>',len(entries))
        if len(entries)!=0:
            print(table(headers, entries))
        else:
            print('No RECORD FOUND')
            
    def run(self):
        actions={
            '1':self.dashboard,'2':self.customers,'3':self.add_customer,'4':self.add_vehicle,
            '5':self.vehicles,'6':self.catalog,'7':self.open_job,'8':self.assign,
            '9':self.add_service,'10':self.add_part,'11':self.complete,'12':self.jobs,
            '13':self.invoice,'14':self.payment,'15':self.invoices,'16':self.inventory,
            '17':self.restock,'18':self.book,'19':self.appointments,'20':self.reports,
            '21':self.export,'22':self.deliver,'23':self.warranty, '24':self.ownerlist}
        while True:
            print(MENU)
            try:
                choice=ask('Choose')
                if choice=='0': print('Goodbye!'); return
                if choice not in actions: print('Unknown option'); continue
                actions[choice]()
            except (MotoCareError,ValueError,KeyError) as exc: print(f'ERROR: {exc}')
            except (EOFError,KeyboardInterrupt): print('\nGoodbye!'); return
    def dashboard(self):
        for k,v in self.a.dashboard.metrics().items(): print(f'{k.replace("_"," ").title()}: {v}')
    def customers(self): self.print_table(['ID','Name','Phone'],[(x.id,x.name,x.phone) for x in self.a.customers.list()])
    
    def add_customer(self):
        name = ask('Name').strip()
        if not name:
            print('ERROR: Name cannot be empty')
            return
        phone = ask('Phone').strip()
        if not phone:
            print('ERROR: Phone cannot be empty')
            return
        email = ask('Email (optional)').strip()
        x = self.a.customer_service.register(name, phone, email)
        print('Created', x.id)

    
    def add_vehicle(self):
        x=self.a.vehicle_service.register(ask('Customer ID'),ask('Registration'),ask('Brand'),ask('Model'),ask('Year')); print('Created',x.id)
    def vehicles(self): self.print_table(['ID','Owner','Registration','Model'],[(x.id,x.customer_id,x.registration,x.brand+' '+x.model) for x in self.a.vehicles.list()])
    def catalog(self):
        self.print_table(['Mechanic ID','Name','Specialty'],[(m.id,m.name,m.specialty) for m in self.a.mechanics.list()])
        self.print_table(['Service ID','Name','Labor price'],[(s.id,s.name,display(s.labor_price)) for s in self.a.catalog.list()])
    def open_job(self): print('Opened',self.a.job_service.open(ask('Vehicle ID'),ask('Complaint')).id)
    
    def assign(self):
        x=self.a.job_service.assign(ask('Job ID'),ask('Mechanic ID')); print('Assigned',x.id)
    def add_service(self):
        x=self.a.job_service.add_service(ask('Job ID'),ask('Service ID')); print('Updated',x.id)
    def add_part(self):
        x=self.a.job_service.add_part(ask('Job ID'),ask('Part ID'),ask('Quantity')); print('Reserved part for',x.id)
    def complete(self): print('Completed',self.a.job_service.complete(ask('Job ID')).id)
    def jobs(self):
        self.print_table(['Job ID','Vehicle','Status','Mechanic'],[(j.id,j.vehicle_id,j.status,j.mechanic_id or '-') for j in self.a.jobs.list()])
    def invoice(self):
        x=self.a.invoice_service.create(ask('Completed job ID')); print(f'Invoice {x.id} | Total {display(x.total)}')
    def payment(self):
        x=self.a.payment_service.collect(ask('Invoice ID'),ask('Amount'),ask('Method (CASH/CARD/UPI)','UPI')); print('Payment',x.id)
    def invoices(self):
        self.print_table(['Invoice','Job','Total','Paid','Balance'],[(i.id,i.job_id,display(i.total),display(i.paid),display(Decimal(i.total)-Decimal(i.paid))) for i in self.a.invoices.list()])
    def inventory(self):
        self.print_table(['Part ID','SKU','Name','Stock','Low?'],[(p.id,p.sku,p.name,p.stock,'YES' if p.stock<=p.reorder_level else '-') for p in self.a.parts.list()])
    def restock(self): print('Stock now',self.a.inventory_service.restock(ask('Part ID'),ask('Quantity')).stock)
    # def book(self):
    #     x=self.a.appointment_service.book(ask('Vehicle ID'),ask('Date (YYYY-MM-DD HH:MM)'),ask('Reason')); print('Booked',x.id)

    def book(self):
        vehicle_id = ask('Vehicle ID').strip()
        date = ask('Date (YYYY-MM-DD HH:MM)')
        try:
            schedule = parse_schedule(date)
        except ValidationError as e:
            print(f'ERROR: {e}')
            return
        reason = ask('Reason').strip()
        x = self.a.appointment_service.book(vehicle_id, schedule, reason)
        print('Booked', x.id)

    def appointments(self):
        self.print_table(['ID','Vehicle','Scheduled','Status'],[(a.id,a.vehicle_id,a.scheduled_for,a.status) for a in self.a.appointments.list()])
    def reports(self):
        print('Revenue:',RevenueReport(self.a.invoices).build())
        print('Jobs by status:',JobReport(self.a.jobs).by_status())
    def export(self):
        path=ExportReport(self.a.jobs).jobs_csv(self.a.store.directory/'exports'/'jobs.csv'); print('Exported to',path)
    def deliver(self):
        jid=ask('Completed job ID')
        invs=[x for x in self.a.invoices.list() if x.job_id==jid]
        if not invs or Decimal(invs[0].paid) < Decimal(invs[0].total): raise ValueError('Fully paid invoice required before delivery')
        print('Delivered',self.a.job_service.deliver(jid).id)
    def warranty(self): print('Issued',self.a.warranty_service.issue(ask('Completed job ID'),ask('Coverage days','30'),ask('Notes','Service workmanship')).id)
    def ownerlist(self):self.print_table(['Owner'],[(x.customer_id, ) for x in self.a.vehicles.list()])
