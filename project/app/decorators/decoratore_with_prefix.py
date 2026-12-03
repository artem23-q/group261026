def add_prefix(prefix):
    def message(func):
        def wrapper(*args, **kwargs):
            return prefix + " " + func(*args, **kwargs)
        return wrapper

    return message

@add_prefix('TEST:')
def test():
    return 'App started successfully'

print(test())