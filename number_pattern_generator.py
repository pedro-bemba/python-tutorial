def number_pattern(n):
    if not isinstance(n, int):
        return 'Argument must be an integer value.'
    elif n < 1:
        return 'Argument must be an integer greater than 0.'
    else:
        pattern = ''
        for num in range(1, n + 1):
            if num > 1:
                pattern += ' '
            pattern += str(num)
    return pattern
        
number_pattern(2)