from datetime import date
import click

current_date = date.today().isoformat()
data=[]
id=0
@click.group("expense-tracker")
def expense_tracker():
    pass

@expense_tracker.command("add")
@click.option('--description', '-d', required=True, help='Описание расхода')
@click.option('--amount', '-a', required=True, type=float, help='Сумма расхода')
def add(id,current_date,description,amount,data):    #Добавление элемента
    id+=1
    date.append()
    

if __name__ == '__main__':
    expense_tracker()
