from datetime import date, datetime
import json
from pathlib import Path



current_date = date.today().isoformat()
data=[]
id_counter=0
counter=0
del_id=0
sum=0
def add(id_counter,current_date,description,amount,data):   #Добавление элемента
    id_counter+=1

    a={
        "ID":id_counter,
        "Date":current_date,
        "Description":description,
        "Amount":amount
    }
    data.append(a)
    Write(data)
    
    return id_counter


def List(data): #Выводим все элементы таблицой  
    print("ID  Date       Description      Amount")
    print("-" * 40)
    for item in data:  
        # Выводим все значения в одной строке
        print(f"{item['ID']:2d}  {item['Date']}  {item['Description']:10}  ${item['Amount']:6d}")
    Limit()

def Delete(data, del_id): #Удаляем элемент по индексу
    if del_id <= len(data):
        data.pop(del_id-1)
        Write(data)
        print(f"Удалено элемент: id-{del_id}")

def Summary(data,sum): #Сумма всех цен
    for i in data:
        sum+=i['Amount']
    print(f"Сумма всех расходов - ${sum}")
    return sum

def Summary_month(data,Datemonth,sum): #Сумма всех цен за месяц
    for i in data:
        date_obj = datetime.fromisoformat(i['Date'])
        if date_obj.month == Datemonth:    
            sum+=i['Amount']
    print(f"Сумма всех расходов за этот месяц - ${sum}")
    return sum

def Limit(sum, lim): #Лимит по расходам
    if sum<lim:
        print("До вашего лимита осталось - $",lim-sum)   
    elif sum==lim:
        print("Вы достигли лимита")
    else:print("Вы превысили лимит")
        
            

def Write(data): #Запись в файл
    base_dir = Path(__file__).parent
    file_path = base_dir / "expense.json"
    with open(file_path,"w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)



while counter<2:
    description=str(input())
    amount=int(input())
    counter = add(counter, current_date, description, amount, data)
#del_id=int(input())
lim=int(input())
#Delete(data, del_id)
List(data)
Summary_month(data,3,sum)

print(data)

