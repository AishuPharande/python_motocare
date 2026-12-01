"""Atomic replace reduces risk of partial writes; one-process educational storage."""
import json
import os
import tempfile
from pathlib import Path
from motocare.core.exceptions import DuplicateError, NotFoundError

class JsonStore:
    def __init__(self, directory: Path):
        self.directory = Path(directory)
        self.directory.mkdir(parents=True, exist_ok=True)
    def _path(self, collection):
        if not collection.replace('_','').isalnum(): raise ValueError('Invalid collection')
        return self.directory / f'{collection}.json'
    def all(self, collection):
        path = self._path(collection)
        if not path.exists(): return []
        with path.open(encoding='utf-8') as f: return json.load(f)
    def write(self, collection, records):
        path = self._path(collection)
        fd, temporary = tempfile.mkstemp(prefix='.'+collection, suffix='.tmp', dir=self.directory)
        try:
            with os.fdopen(fd, 'w', encoding='utf-8') as f:
                json.dump(records, f, ensure_ascii=False, indent=2)
                f.flush()
                os.fsync(f.fileno())
            os.replace(temporary, path)
        finally:
            if os.path.exists(temporary): os.unlink(temporary)
    def insert(self, collection, record):
        records = self.all(collection)
        if any(row['id'] == record['id'] for row in records): raise DuplicateError(f'Duplicate ID {record["id"]}')
        records.append(record)
        self.write(collection, records)

    def get(self, collection, record_id):
        record_id = str(record_id).lower()
        for row in self.all(collection):
            if str(row['id']).lower() == record_id: return row
        raise NotFoundError(f'{collection}: {record_id} not found')

    def update(self, collection, record):
        records = self.all(collection)
        for idx, row in enumerate(records):
            if row['id'] == record['id']:
                records[idx] = record
                self.write(collection, records)
                return
        raise NotFoundError(f'{collection}: {record["id"]} not found')
    def delete(self, collection, record_id):
        records = self.all(collection)
        result = [row for row in records if row['id'] != record_id]
        if len(records) == len(result): raise NotFoundError(f'{collection}: {record_id} not found')
        self.write(collection, result)
