
from PyQt6.QtWidgets import QFrame, QLabel, QLineEdit, QGridLayout, QPushButton, QTextBrowser, QComboBox
import datetime


class CardApp(QFrame):

    def __init__(self):
        super().__init__()
        self.initUI()
        self.set_defaults()
        self.show()

    def initUI(self):

        self.resize(500, 200)
        self.move(300, 200)

        self.setWindowTitle('Business Card App')

        # add objects
        lyt = QGridLayout(self)

        # .. first row
        LB_name = QLabel("Name:")
        lyt.addWidget(LB_name, 0, 0)

        self.LE_name = QLineEdit()
        lyt.addWidget(self.LE_name, 0, 1, 1, 3)

        # .. second row
        LB_address = QLabel("Address:")
        lyt.addWidget(LB_address, 1, 0)

        self.LE_address = QLineEdit()
        lyt.addWidget(self.LE_address, 1, 1, 1, 3)

        # .. third row
        LB_city = QLabel("City:")
        lyt.addWidget(LB_city, 2, 0)

        self.LE_city = QLineEdit()
        lyt.addWidget(self.LE_city, 2, 1, 1, 3)

        # .. forth row
        LB_zip = QLabel("ZIP:")
        lyt.addWidget(LB_zip, 3, 0)

        self.LE_zip = QLineEdit()
        lyt.addWidget(self.LE_zip, 3, 1, 1, 3)

        # .. fifth row
        LB_phone = QLabel("Phone:")
        lyt.addWidget(LB_phone, 4, 0)

        self.LE_phone = QLineEdit()
        lyt.addWidget(self.LE_phone, 4, 1, 1, 3)

        LB_email = QLabel("Email:")
        lyt.addWidget(LB_email, 5, 0)

        self.LE_email = QLineEdit()
        lyt.addWidget(self.LE_email, 5, 1, 1, 3)

        # add a viewer
        self.viewer = QTextBrowser()
        lyt.addWidget(self.viewer, 0, 5, 7, 1)

        LB_DOB = QLabel("DOB:")
        lyt.addWidget(LB_DOB, 6, 0)
        self.DOB_Month = QComboBox()
        lyt.addWidget(self.DOB_Month, 6, 1)
        self.DOB_Month.addItem('January')
        self.DOB_Month.addItem('February')
        self.DOB_Month.addItem('March')
        self.DOB_Month.addItem('April')
        self.DOB_Month.addItem('May')
        self.DOB_Month.addItem('June')
        self.DOB_Month.addItem('July')
        self.DOB_Month.addItem('August')
        self.DOB_Month.addItem('September')
        self.DOB_Month.addItem('October')
        self.DOB_Month.addItem('November')
        self.DOB_Month.addItem('December')

        self.DOB_Date = QComboBox()
        lyt.addWidget(self.DOB_Date, 6, 2)
        days = 31
        for d in range(days):
            self.DOB_Date.addItem(str(d+1))
        self.DOB_Year = QComboBox()
        years = 100
        for y in range(years+1):
            self.DOB_Year.addItem(str(2026 - y))
        lyt.addWidget(self.DOB_Year, 6, 3)




        self.LE_name.editingFinished.connect(self.on_print_clicked)
        self.LE_address.editingFinished.connect(self.on_print_clicked)
        self.LE_city.editingFinished.connect(self.on_print_clicked)
        self.LE_zip.editingFinished.connect(self.on_print_clicked)
        self.LE_phone.editingFinished.connect(self.on_print_clicked)
        self.LE_email.editingFinished.connect(self.on_print_clicked)
        self.DOB_Date.currentIndexChanged.connect(self.on_print_clicked)
        self.DOB_Month.currentIndexChanged.connect(self.on_print_clicked)
        self.DOB_Year.currentIndexChanged.connect(self.on_print_clicked)

    def set_defaults(self):
        pass

    def on_print_clicked(self):
        name = self.LE_name.text()
        address = self.LE_address.text()
        city = self.LE_city.text()
        zip_code = self.LE_zip.text()
        phone = self.LE_phone.text()
        email = self.LE_email.text()

        today = datetime.date.today()

        DOB_month_string = self.DOB_Month.currentText()

        DOB_month_num = datetime.datetime.strptime(
            DOB_month_string, "%B"
        ).month

        DOB_day = int(self.DOB_Date.currentText())
        DOB_year = int(self.DOB_Year.currentText())

        DOB = datetime.date(DOB_year, DOB_month_num, DOB_day)

        # Calculate age
        Age = today.year - DOB.year

        if (today.month, today.day) < (DOB.month, DOB.day):
            Age -= 1

        card = f"""
    Name:    {name}
    Address: {address}
    City:    {city}, {zip_code}
    Phone:   {phone}
    Email:   {email}
    Age:     {Age}
    """

        self.viewer.setText(card)


