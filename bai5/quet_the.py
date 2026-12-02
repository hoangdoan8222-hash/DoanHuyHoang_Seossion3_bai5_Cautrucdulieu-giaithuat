import re
import timeit

# Du lieu mau duoc tai tao tu vi du trong de.
SAMPLE_LOGS = [['VT1024',470],['VT2048',480],['VT1024',485],['VT2048',510],['VT3001',600],['VT1024',720],['VT3001',725],['VT4096',810]]

def make_logs():
    return [row[:] for row in SAMPLE_LOGS]

def make_big_logs(n):
    return [[f'VT{1024+i%4000:04d}', i*1440//n] for i in range(n)]

def format_time(minutes):
    return f'{minutes//60:02d}:{minutes%60:02d}'

def parse_time(value):
    if not re.fullmatch(r'[0-9]{2}:[0-9]{2}', value):
        raise ValueError('Gio quet phai co dang HH:MM tu 00:00 den 23:59')
    h, m = map(int, value.split(':'))
    if h >= 24 or m >= 60:
        raise ValueError('Gio quet phai co dang HH:MM tu 00:00 den 23:59')
    return h*60+m

def normalize_card(card):
    card = card.strip().upper()
    if not re.fullmatch(r'VT[0-9]{4}', card):
        raise ValueError('Ma the phai gom VT va 4 chu so')
    return card

def recent_logs(logs, k):
    if type(k) is not int or k <= 0:
        raise ValueError('So luot phai la so nguyen duong')
    return logs[-k:][::-1]

def add_log(logs, card, time_text):
    card = normalize_card(card)
    minutes = parse_time(time_text)
    if logs and minutes < logs[-1][1]:
        raise ValueError(f'Gio quet khong duoc som hon luot truoc ({format_time(logs[-1][1])})')
    logs.append([card, minutes])

def count_card(logs, card):
    card = normalize_card(card)
    return sum(row[0] == card for row in logs)

def busiest_hour(logs):
    if not logs:
        return None
    # Chi can 24 bo dem, khong phu thuoc n.
    counts = [0]*24
    for _, minutes in logs:
        counts[minutes//60] += 1
    best = 0
    for hour in range(1,24):
        if counts[hour] > counts[best]:
            best = hour
    return best, counts[best]

def benchmark():
    rows = []
    for n in (20000,40000,80000):
        logs = make_big_logs(n)
        a = min(timeit.repeat(lambda: count_card(logs,'VT1024'), number=1, repeat=5))*1000
        b = min(timeit.repeat(lambda: busiest_hour(logs), number=1, repeat=5))*1000
        rows.append((n,a,b))
    return rows
