def table(headers, rows):
    rows = [[str(v) for v in row] for row in rows]
    widths = [max([len(str(headers[i]))] + [len(row[i]) for row in rows]) for i in range(len(headers))]
    fmt = lambda row: ' | '.join(str(v).ljust(widths[i]) for i,v in enumerate(row))
    return '\n'.join([fmt(headers), '-+-'.join('-'*w for w in widths)] + [fmt(row) for row in rows])
