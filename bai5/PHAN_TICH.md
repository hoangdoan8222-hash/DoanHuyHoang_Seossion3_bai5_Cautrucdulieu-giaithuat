# PHAN TICH - VIETTEL TOWER

## Input / Output
- Xem gan nhat: nhap k nguyen duong, tra ve toi da k luot moi nhat theo thu tu dao. k sai bao loi, k lon hon n tra ve tat ca.
- Ghi luot: nhap ma VT va 4 chu so, gio HH:MM hop le. Gio khong nho hon gio cuoi. Neu sai, bao loi va khong thay doi nhat ky.
- Dem theo the: nhap ma hop le, tra ve so lan xuat hien, khong co thi tra 0.
- Gio dong nhat: dem theo 24 gio, neu bang nhau chon gio som hon. Rong thi tra None.
- Do hieu nang: tao du lieu truoc khi do, in ms va ti le. Menu sai bao loi va quay lai menu.
- Thoat: in thong bao va ket thuc. Du lieu chi luu trong bo nho khi chay.

## Luong chuong trinh
Khoi tao nhat ky -> hien menu -> doc lua chon -> kiem tra input -> goi ham nghiep vu -> in ket qua hoac loi -> quay lai menu; chon 5 thi thoat.

## Big-O
Dat m = min(k,n).

| Thao tac | Thoi gian | Bo nho phu |
|---|---|---|
| Xem k luot | O(m) | O(m) |
| Ghi luot | O(1) trung binh amortized | O(1) amortized |
| Dem theo the | O(n) | O(1) |
| Gio dong nhat | O(n + 24) = O(n) | O(24) = O(1) |

Append doi khi can cap phat lai O(n), nhung chi phi trung binh amortized la O(1). Gio dong nhat chi dung 24 bo dem, duyet tu gio 0 den 23, chi cap nhat khi lon hon.

## Do hieu nang
Python 3.13.5 tren moi truong chay thu, khong phai may nguoi hoc. Moi phep do la mot lan goi, lap 5 lan va lay gia tri nho nhat.

| n | Dem (ms) | Ti le | Gio dong nhat (ms) | Ti le |
|---|---:|---:|---:|---:|
| 20000 | 0.5652 | - | 0.9083 | - |
| 40000 | 1.1969 | 2.12 | 1.8841 | 2.07 |
| 80000 | 2.6415 | 2.21 | 4.1636 | 2.21 |

Hai thao tac co do phuc tap O(n), nen ky vong n gap doi thi thoi gian tang gan 2 lan. Ket qua co the dao dong do CPU, cache va tien trinh khac. Khong ket luan tu mot lan do; nen do nhieu lan tren may cua minh.

Bo khung goc chua duoc truy cap; du lieu mau va ten ham duoc tai tao tu de. Thong bao khong dau co the khac bo cham goc.
