files = {
    'fastapi/routing.py': (
        '\n\n# intentional test errors\n'
        'def broken_function(x, y)\n'
        '    return x + y\n\n'
        'def another_broken(items=[]):\n'
        '    items.append(1)\n'
        '    return items\n'
    ),
    'fastapi/applications.py': (
        '\n\ndef setup_broken(self):\n'
        '    self.title = "FastAPI"\n'
        '        self.version = "0.1.0"\n'
    ),
    'fastapi/security/oauth2.py': (
        '\n\nSECRET_KEY = "hardcoded-super-secret-key-123"\n'
        'DB_PASSWORD = "admin1234"\n'
    ),
    'fastapi/utils.py': (
        '\n\ndef average(scores):\n'
        '    return sum(scores) / len(scores)\n\n'
        'def build_string(items):\n'
        '    result = ""\n'
        '    for item in items:\n'
        '        result = result + str(item)\n'
        '    return result\n'
    ),
    'fastapi/exception_handlers.py': (
        '\n\nf = open("error_log.txt", "w")\n'
        'f.write("error happened")\n'
    ),
}

for path, content in files.items():
    with open(path, 'a') as f:
        f.write(content)
    print('Written:', path)

print('All done!')