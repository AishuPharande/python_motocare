def ask(label, default=''):
    suffix=f' [{default}]' if default else ''
    result=input(f'{label}{suffix}: ').strip()
    return result if result else default
