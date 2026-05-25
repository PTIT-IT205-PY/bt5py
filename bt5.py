print('Nhap thong tin benh nhan')

name_patient = input('Nhap ten benh nhan: ')
id_patient = int(input('Nhap ma benh nhan: '))
tempurate = float(input('Nhap nhiet do benh nhan: '))
heart_rate = float(input('Nhip tim benh nhan: '))
weight = float(input('Nhap can nang benh nhan: '))

print('Thong tin benh nhan')
print(f'Benh nhan: {name_patient}')
print(f'Ma BN: {id_patient}')
print(f'Nhiet do BN: {tempurate}')
print(f'Nhip tim benh nhan: {heart_rate}')
print(f'Can nang benh nhan: {weight}')