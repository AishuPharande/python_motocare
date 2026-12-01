import tempfile
import unittest
from decimal import Decimal
from pathlib import Path
from motocare.core.money import money
from motocare.core.validators import required,positive_money
from motocare.core.exceptions import ValidationError,NotFoundError
from motocare.core.events import EventBus
from motocare.repositories.json_store import JsonStore
from motocare.utils.iterators import batches
from motocare.utils.pagination import page
from motocare.utils.dates import parse_schedule
from motocare.utils.formatting import table
from motocare.services.pricing_service import FlatTax,ZeroTax

class UnitTests(unittest.TestCase):
    def test_table_without_rows(self):
        self.assertEqual(table(['Invoice', 'Job'], []), 'Invoice | Job\n--------+----')
    def test_table_sizes_columns_to_values(self):
        self.assertEqual(table(['ID'], [('INV-123',)]), 'ID     \n-------\nINV-123')
    def test_money_rounding(self): self.assertEqual(money('1.005'),Decimal('1.01'))
    def test_tax_strategy(self):
        self.assertEqual(FlatTax().tax(Decimal('100')),Decimal('18.00'))
        self.assertEqual(ZeroTax().tax(Decimal('100')),Decimal('0.00'))
    def test_invalid_amount(self):
        with self.assertRaises(ValidationError): positive_money('NaN','amount')
    def test_required(self):
        with self.assertRaises(ValidationError): required('  ','name')
    def test_events(self):
        bus=EventBus(); seen=[]; bus.subscribe('change',lambda payload:seen.append(payload))
        bus.publish('change',{'id':1}); self.assertEqual(seen,[{'id':1}])
    def test_store(self):
        with tempfile.TemporaryDirectory() as d:
            store=JsonStore(Path(d)); store.insert('records',{'id':'1','name':'A'})
            self.assertEqual(store.get('records','1')['name'],'A')
            with self.assertRaises(NotFoundError): store.get('records','not-there')
    def test_batches(self): self.assertEqual(list(batches(range(5),2)),[[0,1],[2,3],[4]])
    def test_page(self): self.assertEqual(page(list(range(10)),2,3),[3,4,5])
    def test_date(self): self.assertEqual(parse_schedule('2026-11-16 10:30'),'2026-11-16T10:30')

if __name__=='__main__': unittest.main()
