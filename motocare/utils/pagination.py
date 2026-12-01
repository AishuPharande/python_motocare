def page(items, number=1, size=10):
    if number < 1 or size < 1: raise ValueError('Pagination values must be positive')
    return items[(number-1)*size:number*size]
