times = '1h 45m,360s,25m,30m 120s,2h 60s'
sum_minutes = 0

for part in times.split(','):
    part = part.replace(' ', '')
    minutes = 0
    num = ''

    for symbol in part:
        if '0' <= symbol <= '9':
            num += symbol
        else:
            value = int(num)
            num = ''

            if 'h' in symbol:
                minutes += value * 60
            elif 'm' in symbol:
                minutes += value
            else:
                minutes += value // 60

    sum_minutes += minutes

print (sum_minutes)