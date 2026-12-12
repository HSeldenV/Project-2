import csv

from PyQt6.QtWidgets import *

from gui import *


class Logic(QMainWindow, Ui_MainWindow):
    '''
    Logic object for banking
    '''

    PYBANK_ROUTING_NUMBER = 3141592

    HEADER = (
        'username',
        'password',
        'checking account number',
        'checking balance',
        'savings account number',
        'savings balance',
        'first name',
        'last name',
        'routing number'
    )

    def __init__(self) -> None:
        '''
        Init Logic object for PYBANK app
        '''
        super().__init__()
        self.setupUi(self)
        self.combo_to.removeItem(2)
        self.frame_balances.hide()
        self.frame_functional.hide()
        self.read_db()
        self.update_db()
        self.signed_in = False

        self.button_signin.clicked.connect(lambda : self.sign_in())
        self.button_signout.clicked.connect(lambda : self.sign_out())
        self.button_send.clicked.connect(lambda : self.transfer())
        self.button_deposit.clicked.connect(lambda : self.deposit())


    def sign_in(self) -> None:
        '''
        Handles the sign in functionality
        '''
        self.__username = self.line_username.text()
        if self.__username in self.__database:
            if self.line_signin_password.text() == self.__database[self.__username]['password']:
                self.signed_in = True
                self.signin_text = ''
                self.frame_balances.show()
                self.frame_balances.setEnabled(True)
                self.frame_functional.show()
                self.frame_functional.setEnabled(True)
                self.line_username.setText('')
                self.populate_fields()
            else:
                self.signin_text = 'INVALID USERNAME/PASSWORD'
                self.label_signin_info.setStyleSheet('color: red')
                self.label_signin_info.setText(self.signin_text)
                self.line_signin_password.setText('')
        else:
            self.signin_text = 'INVALID USERNAME/PASSWORD'
            self.label_signin_info.setStyleSheet('color: red')
        self.label_signin_info.setText(self.signin_text)
        self.line_signin_password.setText('')
        if self.signed_in:
            self.frame_signin.setEnabled(False)
            self.frame_signin.hide()
        

    def sign_out(self) -> None:
        '''
        Handles the sign out functionality
        '''
        self.signed_in = False
        self.depopulate_fields()
        self.frame_functional.setEnabled(False)
        self.frame_functional.hide()
        self.frame_balances.setEnabled(False)
        self.frame_balances.hide()
        self.frame_signin.show()
        self.frame_signin.setEnabled(True)


    def read_db(self) -> None:
        '''
        Reads data from database
        '''
        with open('db.csv', newline='') as db:
            reader = csv.reader(db)
            is_first_row = True
            self.__database = {}
            for row in reader:
                if is_first_row:
                    is_first_row = False
                    continue
                self.__database[row[0]] = {
                    'username' : row[0],
                    'password' : row[1],
                    'checking account number' : row[2],
                    'checking balance' : float(row[3]),
                    'savings account number' : row[4],
                    'savings balance' : float(row[5]),
                    'first name' : row[6],
                    'last name' : row[7],
                    'routing number' : row[8]
                }
            

    def update_db(self) -> None:
        '''
        Updates database with new data
        '''

        with open('db.csv', 'w', newline='') as db:
            writer = csv.writer(db)
            writer.writerow(Logic.HEADER)
            for user in self.__database:
                row = (
                    self.__database[user]['username'],
                    self.__database[user]['password'],
                    self.__database[user]['checking account number'],
                    self.__database[user]['checking balance'],
                    self.__database[user]['savings account number'],
                    self.__database[user]['savings balance'],
                    self.__database[user]['first name'],
                    self.__database[user]['last name'],
                    self.__database[user]['routing number']
                )
                writer.writerow(row)


    def populate_fields(self) -> None:
        '''
        Populates and updates fields
        '''
        # Greeting
        first_name = self.__database[self.__username]['first name']
        self.label_greeting.setText(f'Hello, {first_name}')

        # Checking Account
        checking_num_trunc = self.__database[self.__username]['checking account number'][-4:]
        self.label_checking.setText(f'Checking (----{checking_num_trunc})')
        checking_bal = round(self.__database[self.__username]['checking balance'], 2)
        if checking_bal >= 0:
            self.label_checking_bal.setStyleSheet('')
            self.label_checking_bal.setText(f'${checking_bal:.2f}')
        else:
            self.label_checking_bal.setStyleSheet('color: red')
            self.label_checking_bal.setText(f'-${-checking_bal:.2f}')

        # Savings Account
        savings_num_trunc = self.__database[self.__username]['savings account number'][-4:]
        self.label_savings.setText(f'Savings (----{savings_num_trunc})')

        savings_bal = round(self.__database[self.__username]['savings balance'], 2)
        if savings_bal >= 0:
            self.label_savings_bal.setStyleSheet('')
            self.label_savings_bal.setText(f'${savings_bal:.2f}')
        else:
            self.label_savings_bal.setStyleSheet('color: red')
            self.label_savings_bal.setText(f'-${-checking_bal:.2f}')

        # Transfer Menus
        self.combo_from.setItemText(
            0, f'From: Checking (----{checking_num_trunc})'
        )
        self.combo_from.setItemText(
            1, f'From: Savings (----{savings_num_trunc})'
        )

        self.combo_to.setItemText(
            0, f'To: Savings (----{savings_num_trunc})'
        )
        self.combo_to.setItemText(
            1, f'To: Checking (----{checking_num_trunc})'
        )


    def depopulate_fields(self) -> None:
        '''
        Depopulate fields upon sign out
        '''
        # Greeting
        self.label_greeting.setText('Welcome')

        # Checking Account
        self.label_checking.setText('Checking (----)')
        self.label_checking_bal.setStyleSheet('')
        self.label_checking_bal.setText('$---')

        # Savings Account
        self.label_savings.setText('Savings (----)')
        self.label_savings_bal.setStyleSheet('')
        self.label_savings_bal.setText('$---')

        # Transfer Menus
        self.combo_from.setItemText(
            0, 'From: Checking (----)'
        )
        self.combo_from.setItemText(
            1, 'From: Savings (----)'
        )

        self.combo_to.setItemText(
            0, 'To: Savings (----)'
        )
        self.combo_to.setItemText(
            1, 'To: Checking (----)'
        )


    def transfer(self) -> None:
        '''
        Transfer functionality
        '''
        if (self.combo_from.currentIndex() + self.combo_to.currentIndex()) ** 2 == 1:
            self.error_text_transfer = 'Cannot transfer to and from the same account'
            self.label_transfer_info.setStyleSheet('color: red')
            self.label_transfer_info.setText(self.error_text_transfer)
            return

        amount = self.line_transfer_amount.text().strip()
        if len(amount) == 0:
            self.error_text_transfer = 'Enter amount'
            self.label_transfer_info.setStyleSheet('color: red')
            self.label_transfer_info.setText(self.error_text_transfer)
            self.line_transfer_amount.setFocus()
            return
        if '.' in amount:
            if len(amount.split('.')[1]) > 2:
                self.error_text_transfer = 'Invalid amount'
                self.label_transfer_info.setStyleSheet('color: red')
                self.label_transfer_info.setText(self.error_text_transfer)
                self.line_transfer_amount.setFocus()
                return
        try:
            amount = float(amount)
        except:
            self.error_text_transfer = 'Invalid amount'
            self.label_transfer_info.setStyleSheet('color: red')
            self.label_transfer_info.setText(self.error_text_transfer)
            self.line_transfer_amount.setFocus()
            return
        

        if self.combo_from.currentIndex() == 0:
            if self.__database[self.__username]['checking balance'] < amount:
                self.error_text_transfer = 'Insufficient Funds'
                self.label_transfer_info.setStyleSheet('color: red')
                self.label_transfer_info.setText(self.error_text_transfer)
                self.line_transfer_amount.setFocus()
                return
            else:
                self.__database[self.__username]['checking balance'] -= amount
        else:
            if self.__database[self.__username]['savings balance'] < amount:
                self.error_text_transfer = 'Insufficient Funds'
                self.label_transfer_info.setStyleSheet('color: red')
                self.label_transfer_info.setText(self.error_text_transfer)
                self.line_transfer_amount.setFocus()
                return
            else:
                self.__database[self.__username]['savings balance'] -= amount

        if self.combo_to.currentIndex() == 0:
            self.__database[self.__username]['savings balance'] += amount
        elif self.combo_to.currentIndex() == 1:
            self.__database[self.__username]['checking balance'] += amount
        
        self.label_transfer_info.setStyleSheet('color: green')
        self.label_transfer_info.setText('Transfer Successful')
        self.line_transfer_amount.setText('')
        self.line_transfer_amount.setFocus()

        self.update_db()
        self.read_db()
        self.populate_fields()


    def deposit(self) -> None:
        '''
        Handles the deposit functionality
        '''
        name = self.label_deposit_name.text().strip()
        if len(name) == 0:
            self.error_text_deposit = 'Enter name'
            self.label_deposit_info.setStyleSheet('color: red')
            self.label_deposit_info.setText(self.error_text_deposit)
            self.line_deposit_name.setFocus()
            return

        amount = self.line_deposit_amount.text().strip()
        if len(amount) == 0:
            self.error_text_deposit = 'Enter amount'
            self.label_deposit_info.setStyleSheet('color: red')
            self.label_deposit_info.setText(self.error_text_deposit)
            self.line_deposit_amount.setFocus()
            return
        if '.' in amount:
            if len(amount.split('.')[1]) > 2:
                self.error_text_deposit = 'Invalid amount'
                self.label_deposit_info.setStyleSheet('color: red')
                self.label_deposit_info.setText(self.error_text_deposit)
                self.line_deposit_amount.setFocus()
                return
        try:
            amount = float(amount)
        except:
            self.error_text_deposit = 'Invalid amount'
            self.label_deposit_info.setStyleSheet('color: red')
            self.label_deposit_info.setText(self.error_text_deposit)
            self.line_deposit_amount.setFocus()
            return

        account_from = self.line_deposit_account.text()
        if len(account_from) == 0:
            self.error_text_deposit = 'Enter account number'
            self.label_deposit_info.setStyleSheet('color: red')
            self.label_deposit_info.setText(self.error_text_deposit)
            self.line_deposit_account.setFocus()
            return
        try:
            int(account_from)
        except:
            self.error_text_deposit = 'Invalid account number'
            self.label_deposit_info.setStyleSheet('color: red')
            self.label_deposit_info.setText(self.error_text_deposit)
            self.line_deposit_account.setFocus()
            return

        routing_from = self.line_deposit_routing.text()
        if len(routing_from) == 0:
            self.error_text_deposit = 'Enter routing number'
            self.label_deposit_info.setStyleSheet('color: red')
            self.label_deposit_info.setText(self.error_text_deposit)
            self.line_deposit_routing.setFocus()
            return
        try:
            int(account_from)
        except:
            self.error_text_deposit = 'Invalid routing number'
            self.label_deposit_info.setStyleSheet('color: red')
            self.label_deposit_info.setText(self.error_text_deposit)
            self.line_deposit_routing.setFocus()
            return

        self.__database[self.__username]['checking balance'] += amount
        self.line_deposit_account.setText('')
        self.line_deposit_amount.setText('')
        self.line_deposit_name.setText('')
        self.line_deposit_routing.setText('')
        self.label_deposit.setStyleSheet('color: green')
        self.label_deposit.setText('Deposit Successful')
        self.populate_fields()
        self.update_db()
