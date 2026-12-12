import csv
from re import search

from PyQt6.QtWidgets import *

from gui import *


class Logic(QMainWindow, Ui_MainWindow):
    '''
    Logic object for banking
    '''

    PYBANK_ROUTING_NUMBER = 3141592

    def __init__(self) -> None:
        '''
        Init Logic object for PYBANK app
        '''
        super().__init__()
        self.setupUi(self)

        self.button_signin.clicked.connect(lambda : self.sign_in())


    def sign_in(self):
        print('yep')


    def sign_out(self):
        pass


    def read_csv(self):
        with open('db.csv', newline='') as db:
            reader = csv.reader(db)
            header = [
                'username',
                'password',
                'checking account number',
                'checking balance',
                'savings account number',
                'savings balance',
                'first name',
                'last name',
                'routing number'
                ]
            is_first_row = True
            self.__dont_hack_this = {}
            for row in reader:
                if is_first_row:
                    is_first_row = False
                    continue
                self.__no_hack_pls[row[0]] = {
                    'username' : row[1],
                    'password' : row[2],
                    'checking account number' : row[3],
                    'checking balance' : row[4],
                    'savings account number' : row[5],
                    'savings balance' : row[6],
                    'first name' : row[7],
                    'last name' : row[8],
                    'routing number' : row[9]
                }
            

    def update_csv(self):
        pass


    def get_acct_num(self):
        pass





