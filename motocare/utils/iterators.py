def batches(iterable, size):
    if size < 1: raise ValueError('size must be positive')
    iterator = iter(iterable)
    while True:
        batch = []
        for _ in range(size):
            try: batch.append(next(iterator))
            except StopIteration: break
        if not batch: return
        yield batch
