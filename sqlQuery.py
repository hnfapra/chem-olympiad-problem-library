import sqlite3

data = sqlite3.Connection('database/pdfDatabase.db')

data.execute('''
INSERT INTO ChemPDF
VALUES
("Indonesian City Level 2015", "database/pdf/osk kimia 2015.pdf", "2015", "Indonesian OSN", FALSE),
("Indonesian City Level 2016", "database/pdf/osk kimia 2016.pdf", "2016", "Indonesian OSN", FALSE),
("Indonesian City Level 2017", "database/pdf/osk kimia 2017.pdf", "2017", "Indonesian OSN", FALSE),
("Indonesian City Level 2018", "database/pdf/OSK Kimia 2018.pdf", "2018", "Indonesian OSN", FALSE),
("Indonesian City Level 2019", "database/pdf/OSK kimia 2019.pdf", "2019", "Indonesian OSN", FALSE),
("Indonesian City Level 2020", "database/pdf/osk kimia 2020.pdf", "2020", "Indonesian OSN", FALSE),
("Indonesian City Level 2021", "database/pdf/osk kimia 2021.pdf", "2021", "Indonesian OSN", FALSE),
("Indonesian City Level 2022", "database/pdf/OSK KIMIA 2022.pdf", "2022", "Indonesian OSN", FALSE),
("Indonesian City Level 2023", "database/pdf/osk kimia 2023.pdf", "2023", "Indonesian OSN", FALSE),
("Indonesian City Level 2024", "database/pdf/OSNK Soal Kimia 2024 (2).pdf", "2024", "Indonesian OSN", FALSE)
''')

cursor = data.cursor()
cursor.execute('''SELECT * FROM ChemPDF WHERE Year = "2022"''')
output = cursor.fetchall()
for i in output:
    print(i)