'''
xlrd : To read the excel files we use xlrd

To install xlrd
Go to command prompt --> pip install xlrd==1.2.0

STEP1 : import xlrd
STEP2 : open the excel workbook
workbook = xlrd.open_workbook("excel_filepath)
STEP3 : open the worksheet
worksheet = workbook.sheet_by_name("SheetName")
STEP4 : Convert sheet object to the generator object
rows = worksheet.get_rows()
STEP5 : Traverse on the generator object and fetch the data


'''

import xlrd

# from Ramya_notes.reading_excel import excel_workbook

path = r'C:\Users\Sai Nagesh\PycharmProjects\PythonProject\selenium_training\locators_\M15_candidates_data.xlsx'

## open the excel workbook
excel_workbook = xlrd.open_workbook(path)
#print(excel_workbook)                     ## Book object

## open the worksheet
worksheet = excel_workbook.sheet_by_name('personal_data')
#print(worksheet)                          ## Sheet object

## convert the sheet object to the generator object
rows = worksheet.get_rows()
# print(rows)                             ## generator object

##----------------------------------------------------------------------------------------------------------------------
# for ele in rows:
#     print(ele)

# ## [text:'name', text:'place', text:'phone_num', text:'email_id']
# ## [text:'Shreekar', text:'Mumbai', number:9080706050.0, text:'shreekar@gmail.com']
# ## [text:'Thrithu', text:'Chennai', number:9181716151.0, text:'thrithu@gmail.com']
# ## [text:'Sai Kiran', text:'Bengaluru', number:9283746566.0, text:'kiran@gmail.com']
# ## [text:'Sai Nagesh', text:'Delhi', number:8090767890.0, text:'nagesh@gmail.com']

##----------------------------------------------------------------------------------------------------------------------
# for ele in rows:
#     print(ele[0], ele[1], ele[2], ele[3])
#
# ## text:'name' text:'place' text:'phone num' text:'email.id'
# ## text:'Shreekar' text:'Mumbai' text:'9080706050' text:'shreekar@gmail.com'
# ## text:'Thrithu' text:'Chennai' text:'9181716151' text:'thrithu@gmail.com'
# ## text:'Sai Kiran' text:'Bengaluru' text:'9283746566' text:'kiran@gmail.com'
# ## text:'Sai Nagesh' text:'Delhi' text:'8090767890' text:'nagesh@gmail.com'

##----------------------------------------------------------------------------------------------------------------------
# for ele in rows:
#     print(ele[0].value, ele[1].value, ele[2].value, ele[3].value)
#
# ## name place phone num email.id
# ## Shreekar Mumbai 9080706050 shreekar@gmail.com
# ## Thrithu Chennai 9181716151 thrithu@gmail.com
# ## Sai Kiran Bengaluru 9283746566 kiran@gmail.com
# ## Sai Nagesh Delhi 8090767890 nagesh@gmail.com

##----------------------------------------------------------------------------------------------------------------------
# d = {}
#
# for ele in rows:
#     d[ele[0].value] = (ele[1].value, ele[2].value, ele[3].value)
#
# # print(d)
#
# print(d['Sai Nagesh'])






