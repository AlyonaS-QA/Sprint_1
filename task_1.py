str = '1h 45m,360s,25m,30m 120s,2h 60s'
time_list = str.replace(' ',',').split(',')
minutes = 0
for t in time_list:
    if 'h' in t:
        new_t = t.replace('h','')
        minutes += int(new_t)*60
    elif 's' in t:
        new_t = t.replace('s','')
        minutes += int(new_t)/60
    else:
        new_t = t.replace('m','')
        minutes += int(new_t)

print(minutes)