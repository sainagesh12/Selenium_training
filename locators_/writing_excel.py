'''
openpyxl : openpyxl is a Python library used to read, write, and modify Excel files
To install openpyxl ---> pip install openpyxl

'''

# from openpyxl import Workbook
#
# # from Ramya_notes.findelements__ import data_list
#
# ##initialize excel file
# workbook = Workbook()
#
# ##initialize worksheet
# worksheet = workbook.active
#
# ##set the title for the worksheet(optional)
# worksheet.title = 'personal_data'
#
# ## enter the data
# worksheet['A1'] = 'name'
# worksheet['B1'] = 'place'
# worksheet['C1'] = 'phone num'
# worksheet['D1'] = 'email.id'
#
# data_list = [
#     ['Shreekar', 'Mumbai', '9080706050', 'shreekar@gmail.com'],
#     ['Thrithu', 'Chennai', '9181716151', 'thrithu@gmail.com'],
#     ['Sai Kiran', 'Bengaluru', '9283746566', 'kiran@gmail.com'],
#     ['Sai Nagesh', 'Delhi', '8090767890', 'nagesh@gmail.com']
# ]
#
# for data in data_list:
#     worksheet.append(data)
#
# ## save the excel file
# # workbook.save('M15_candidates_data.xlsx')
#
# ## save the excel file in a different location
# workbook.save(r'C:\Users\Sai Nagesh\PycharmProjects\PythonProject\selenium_training\files\m15_data.xlsx')

########################################################################################################################

## ANALYZE THE BELOW CODE

from openpyxl import Workbook
from openpyxl.reader.excel import load_workbook
from openpyxl.styles import Font, PatternFill, Border, Alignment

## create the excel workbook
excel_workbook = Workbook()

## initialize the worksheet
worksheet = excel_workbook.active

## set a name for the worksheet(optional)
worksheet.title = 'personal_information'
#
# ## Adding the data
# worksheet['A1'] = 'name'
# worksheet['B1'] = 'place'
# worksheet['C1'] = 'salary'
# worksheet['D1'] = 'email_id'
#
# ## Font formatting
# worksheet['A1'].font = Font(name='Arial', bold='True', italic='True', color='FF0000') ## formats individual cell
#
# data_list = [
#     ['Vihaan', 'Delhi', '50000', 'vihaan@gmail.com'],
#     ['Siddharth', 'Mumbai', '55000', 'siddu@gmail.com'],
#     ['Saina', 'Hyderabad', '60000', 'saina@gmail.com'],
#     ['Risto', 'Pune', '65000', 'risto@gmail.com'],
#     ['Goku', 'Assam', '70000', 'goku@gmail.com'],
#     ['Paresh', 'Gujurat', '75000', 'paresh@gmail.com']
# ]
#
# for row in data_list:
#     worksheet.append(row)
#
# excel_workbook.save('file1.xlsx')

##----------------------------------------------------------------------------------------------------------------------
## formatting entire row
##define styles
# bold_font = Font(bold=True, color = 'FFFFFF')
# fill = PatternFill(start_color = '0000FF', end_color='0000FF', fill_type='solid')
# for cell in worksheet[1]:
#     cell.font = bold_font
#     cell.fill = fill

##----------------------------------------------------------------------------------------------------------------------
## Add a new sheet to the existing workbook

## load existing workbook
# workbook = load_workbook('file1.xlsx')
#
# ## create a new sheet
# new_sheet = workbook.create_sheet(title="title")
#
# #write the data as usual
# ## Adding the data
# worksheet['A1'] = 'name'
# worksheet['B1'] = 'place'
# worksheet['C1'] = 'salary'
# worksheet['D1'] = 'email_id'
#
# ## Font formatting
# worksheet['A1'].font = Font(name='Arial', bold='True', italic='True', color='FF0000') ## formats individual cell
#
# data_list = [
#     ['Vihaan', 'Delhi', '50000', 'vihaan@gmail.com'],
#     ['Siddharth', 'Mumbai', '55000', 'siddu@gmail.com'],
#     ['Saina', 'Hyderabad', '60000', 'saina@gmail.com'],
#     ['Risto', 'Pune', '65000', 'risto@gmail.com'],
#     ['Goku', 'Assam', '70000', 'goku@gmail.com'],
#     ['Paresh', 'Gujurat', '75000', 'paresh@gmail.com']
# ]
#
# for row in data_list:
#     worksheet.append(row)
#
# #save the file
# excel_workbook.save('file1.xlsx')

##----------------------------------------------------------------------------------------------------------------------

# ## save the excel file
# # excel_workbook.save('emp_data.xlsx)
#
# ## save the excel file in a different location
# excel_workbook.save(r'C:\Users\Sai Nagesh\PycharmProjects\PythonProject\selenium_training\files')

##----------------------------------------------------------------------------------------------------------------------

## Clear the cell's value

# from openpyxl import load_workbook
#
# workbook = load_workbook("emp_data.xlsx")
# worksheet = workbook.active
#
# worksheet['A1'] = None        ## Clears the value and formats in cell A1
#
# workbook.save("emp_data.xlsx")

##----------------------------------------------------------------------------------------------------------------------

# ## Delete the entire row or column
#
# from openpyxl import load_workbook
#
# workbook = load_workbook("emp_data.xlsx")
# worksheet = workbook.active
#
# worksheet.delete_rows(1)     ## Delete row 1
# worksheet.delete_cols(1)     ## Delete col 1  





