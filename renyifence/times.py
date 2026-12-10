"""Integer multiplicity validation."""
def count(value):
    if type(value) is not int or value < 0:
        raise ValueError('expected a nonnegative integer count')
    return value
