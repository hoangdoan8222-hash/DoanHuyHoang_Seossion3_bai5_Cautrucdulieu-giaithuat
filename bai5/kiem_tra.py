import unittest
import subprocess
import sys
import time
from quet_the import *

class TestLogs(unittest.TestCase):
    def test_recent(self):
        logs = make_logs()
        self.assertEqual(recent_logs(logs,3),logs[-3:][::-1])
        self.assertEqual(len(recent_logs(logs,99)),8)
        with self.assertRaises(ValueError): recent_logs(logs,0)
    def test_add(self):
        logs = make_logs()
        add_log(logs,'vt1024','13:30')
        self.assertEqual(logs[-1],['VT1024',810])
        with self.assertRaises(ValueError): add_log(logs,'VT1024','13:29')
        self.assertEqual(len(logs),9)
    def test_invalid(self):
        for hour in ('7:05','24:00','08:60','08-30'):
            with self.assertRaises(ValueError): parse_time(hour)
        with self.assertRaises(ValueError): normalize_card('VT12')
    def test_count(self):
        self.assertEqual(count_card(make_logs(),'vt1024'),3)
    def test_busiest(self):
        self.assertEqual(busiest_hour(make_logs()),(8,3))
        self.assertEqual(busiest_hour([['VT1024',60],['VT1024',120]]),(1,1))
        self.assertIsNone(busiest_hour([]))
    def test_large(self):
        logs = make_big_logs(200000)
        start = time.perf_counter()
        count_card(logs,'VT1024')
        busiest_hour(logs)
        self.assertLess(time.perf_counter()-start,3)
    def test_cli(self):
        result = subprocess.run([sys.executable,'main.py'],input='1\n3\n3\n2\n3\n1\nvt1024\n1\n0\n2\nVT1024\n24:00\n9\n5\n',text=True,capture_output=True,timeout=10)
        self.assertEqual(result.returncode,0)
        for text in ('13:30 | VT4096','08:00-08:59 voi 3 luot','The VT1024 quet 3 luot','So luot phai la so nguyen duong','Gio quet phai co dang','Lua chon khong hop le','Da luu nhat ky. Tam biet!'):
            self.assertIn(text,result.stdout)

if __name__ == '__main__': unittest.main()
