class acc():
    def __init__(self, name, accno):
        self.name = name
        self.accno = accno

    def access(self):
        n = input('Enter Your Name: ')
        if n == self.name:
            no = int(input('Enter Account No (Must contain 8 digits): '))
            if no == self.accno:
                print('Access Granted!')
                return True
            else:
                print('Access Denied, Incorrect Account Number!')
                return False
        else:
            print('User Not Found!')
            return False


class bank(acc):
    def __init__(self, name, accno):
        super().__init__(name, accno)
        self.amount = 50000   # initial balance

    def options(self):
        if self.access():
            print('\nHow can we help you?')
            print('1. Check balance')
            print('2. Withdraw Money')
            print('3. Deposit Money')
            print('4. KYC')

            choice = int(input('Select your choice (1/2/3/4): '))

            if choice == 1:
                self.balance()

            elif choice == 2:
                self.withdraw()

            elif choice == 3:
                self.deposit()

            elif choice == 4:
                print('KYC process initiated...')
                self.kyc()

            else:
                print('Invalid Option!')

    def balance(self):
        print(f'{self.name}, Your Account {self.accno} Balance is: Rs.{self.amount}')
        ans=input('Anything else you want to do?(YES/NO)')
        if ans == 'yes':
            print('What else we can do for you?')
            print('1. Check balance')
            print('2. Withdraw Money')
            print('3. Deposit Money')
            print('4. KYC')

            choice = int(input('Select your choice (1/2/3/4): '))

            if choice == 1:
                self.balance()

            elif choice == 2:
                self.withdraw()

            elif choice == 3:
                self.deposit()

            elif choice == 4:
                print('KYC process initiated...')
                self.kyc()

            else:
                print('Invalid Option!')
        else:
            print('Thank You,Visit Again!')
        

    def withdraw(self):
        amnt = int(input('Enter Amount to Withdraw: '))

        if amnt <= self.amount:
            self.amount =self.amount - amnt
            print(f'Rs.{amnt} debited from your account {self.accno}')
            self.balance()
        else:
            print('Insufficient Balance!')

    def deposit(self):
        amnt = int(input('Enter Amount to Deposit: '))
        self.amount = self.amount + amnt
        print(f'Your Account {self.accno} is credited with Rs.{amnt}')
        self.balance()

        
    def kyc(self):
        name=input('Enter Your Name: ')
        if name == self.name:
            dob=input('Enter Your DOB(dd-mm-yyyy): ')
            doc=int(input('Enter Adhaar No: '))
            print(f'{self.name}, your KYC has been successfully completed.')

        else:
            print('User Not Found')

        ans=input('Anything else you want to do?(YES/NO)')
        if ans == 'yes':
            print('What else we can do for you?')
            print('1. Check balance')
            print('2. Withdraw Money')
            print('3. Deposit Money')
            print('4. KYC')

            choice = int(input('Select your choice (1/2/3/4): '))

            if choice == 1:
                self.balance()

            elif choice == 2:
                self.withdraw()

            elif choice == 3:
                self.deposit()

            elif choice == 4:
                print('KYC process initiated...')
                self.kyc()

            else:
                print('Invalid Option!')
        else:
            print('Thank You,Visit Again!')
        


b = bank('Azka', 12345678)
b1=bank('Riya',87654321)
b2=bank('George',13579246)
b.options()
##b1.options()
##b2.options()
