import datetime

def logger(path):
    def __logger(old_function):
        def new_function(*args, **kwargs):
            start = datetime.datetime.now()
            result = old_function(*args, **kwargs)
            with open(path, 'a') as f:
                f.write(f'start time: {start}\n')
                f.write(f'func name: {old_function.__name__}\n')
                f.write(f'args: {args}\n')
                f.write(f'kwargs: {kwargs}\n')
                f.write(f'result: {result}\n')
                f.write(f'{20*'=='}\n')
                return result
        return new_function
    return __logger

@logger('check_prev_hw')
def parse_nested_list(lst):
    """Возвращает плоский список"""
    result = []
    for item in lst:
        if isinstance(item, list):
            result.extend(parse_nested_list(item))  # расширяем результат
        else:
            result.append(item)
    return result
