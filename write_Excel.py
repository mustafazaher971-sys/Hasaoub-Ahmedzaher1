from pathlib import Path  # المكتبة الأساسية أولاً
import openpyxl  # المكتبة الخارجية ثانياً

excelfaile = openpyxl.Workbook()
print(excelfaile.sheetnames)

zaher = excelfaile.active
zaher.taitle ='Ahmedzaher'

excelfaile.create_sheet()
excelfaile.create_sheet()
excelfaile.create_sheet(index=1, title='farstsheet')

del excelfaile['farstsheet']

sheet = excelfaile['Sheet1']
sheet['A1'] = 'hello wrled'
print(sheet['A1'].value)

sheet = excelfaile['Sheet']
sheet['C1'] = 'Ahmed'
sheet['C2'] = 'zaher'
sheet['C3'] = 'mohmed'
sheet['C4'] = 'hamza'
for row in sheet["C1:C4"]:
    for cell in row:
        print(cell.value)

excelfaile.save(filename= Path.home() / Path('Desktop') / 'Ahmed1.xlsx')