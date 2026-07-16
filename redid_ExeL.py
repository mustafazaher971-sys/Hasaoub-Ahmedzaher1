from pathlib import Path 
import openpyxl  

excelfaile = openpyxl.load_workbook(Path.home().joinpath('Desktop', 'example.xlsx'))
print(excelfaile.sheetnames)
Sheet1 = excelfaile['Sheet1']
print(Sheet1.title)
activeSheet = excelfaile.active
print(activeSheet.title)
print(Sheet1['A1'].value)
print(Sheet1['B1'].value)
print(Sheet1['C1'].value)
print(Sheet1['C1'].row)
print(Sheet1['C1'].column)
print(Sheet1.cell(row=1, column=2).value)

print('_' * 50)

for i in range(1, 7):
    print(1, Sheet1.cell(row=i, column=1).value)

    print('_' * 50)
    total = 0
    for i in range(1, 7):
        print(Sheet1.cell(row=i, column=1).value ,Sheet1.cell(row=i, column=2).value)
        total += Sheet1.cell(row=i, column=2).value
        print(f'tha total salare of tha employees is {total}')

        print('_' * 50)
        print(Sheet1.max_row)
        print(Sheet1.max_column)
