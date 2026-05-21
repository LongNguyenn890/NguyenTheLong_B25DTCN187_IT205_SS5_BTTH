quantity = int(input('Nhap so luong nhan vien: '))

for employee_number in range(1, quantity + 1):
    emloyee_name = input('Nhap ten nhan vien: ')
    days_of_work = int(input('Nhap so ngay lam: '))

    if days_of_work < 0 or days_of_work > 22:
        print('Du lieu khong hop le')
        continue
    if days_of_work == 0:
        print('Nhan vien nghi ca thang')
    else:
        print(f'{emloyee_name}: ', end=' ')
        for star in range(0, days_of_work):
            print('*', end = '')
        print()
        if days_of_work >= 18:
            print('Lam viec cham chi')
        elif days_of_work < 10:
            print('Lam viec it')
        else:
            print('Lam viec binh thuong')