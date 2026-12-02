from quet_the import *

MENU = '''===== VIETTEL TOWER - NHAT KY QUET THE =====
1. Xem cac luot quet gan nhat
2. Ghi luot quet moi
3. Tra cuu
4. Do hieu nang
5. Thoat'''

def main():
    logs = make_logs()
    while True:
        print(MENU)
        try:
            choice = input('Chon chuc nang (1-5): ').strip()
            if choice == '1':
                raw = input('So luot can xem: ').strip()
                if not raw.isascii() or not raw.isdigit():
                    raise ValueError('So luot phai la so nguyen duong')
                for i,(card,minutes) in enumerate(recent_logs(logs,int(raw)),1):
                    print(f'{i}. {format_time(minutes)} | {card}')
            elif choice == '2':
                card = input('Ma the: ')
                hour = input('Gio quet (HH:MM): ')
                add_log(logs,card,hour)
                print('Da ghi luot quet moi.')
            elif choice == '3':
                print('1. So luot cua mot the  2. Gio dong nhat')
                sub = input('Chon tra cuu: ').strip()
                if sub == '1':
                    card = normalize_card(input('Ma the: '))
                    print(f'The {card} quet {count_card(logs,card)} luot.')
                elif sub == '2':
                    result = busiest_hour(logs)
                    if result is None:
                        print('Chua co luot quet nao.')
                    else:
                        h,c = result
                        print(f'Gio dong nhat: {h:02d}:00-{h:02d}:59 voi {c} luot.')
                else:
                    print('Lua chon khong hop le.')
            elif choice == '4':
                print('n | dem luot mot the (ms) | gio dong nhat (ms)')
                prev = None
                for n,a,b in benchmark():
                    if prev:
                        print(f'{n} | {a:.2f} (x{a/prev[0]:.1f}) | {b:.2f} (x{b/prev[1]:.1f})')
                    else:
                        print(f'{n} | {a:.2f} | {b:.2f}')
                    prev = a,b
            elif choice == '5':
                print('Da luu nhat ky. Tam biet!')
                break
            else:
                print('Lua chon khong hop le, vui long nhap so tu 1 den 5.')
        except ValueError as error:
            print(f'Loi: {error}')
        except (EOFError, KeyboardInterrupt):
            break

if __name__ == '__main__':
    main()
