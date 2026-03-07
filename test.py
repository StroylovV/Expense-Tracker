from datetime import date, datetime
import json
from pathlib import Path



current_date = date.today().isoformat()
data=[]
id_counter=0
counter=0
del_id=0
sum=0
base_dir = Path(__file__).parent
file_path = base_dir / "expense.json"

def load_data():

    if file_path.exists():
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except(json.JSONDecodeError, FileExistsError):
            print("Файл поврежден или пуст, создаем новый список")
            return []

def Save_data(data): #Запись в файл
    
    with open(file_path,"w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


data = load_data()
print(f"Загружено {len(data)} записей")

def add(id_counter,current_date,description,amount,data):   #Добавление элемента
    id_counter+=1

    a={
        "ID":id_counter,
        "Date":current_date,
        "Description":description,
        "Amount":amount
    }
    data.append(a)
    Save_data(data)
    
    return id_counter


def List(data, lim): #Выводим все элементы таблицой  
    print("ID  Date       Description      Amount")
    print("-" * 40)
    for item in data:  
        # Выводим все значения в одной строке
        print(f"{item['ID']:2d}  {item['Date']}  {item['Description']:10}  ${item['Amount']:6d}")
    total=Summary(data)
    Limit(total, lim)

def Delete(data, del_id): #Удаляем элемент по индексу
    if del_id <= len(data):
        data.pop(del_id-1)
        Save_data(data)
        print(f"Удалено элемент: id-{del_id}")

def Summary(data): #Сумма всех цен
    sum=0
    for i in data:
        sum+=i['Amount']
    print(f"Сумма всех расходов - ${sum}")
    return sum
#Подумать зачем мы передаем сюда sum
def Summary_month(data,Datemonth,sum): #Сумма всех цен за месяц
    for i in data:
        date_obj = datetime.fromisoformat(i['Date'])
        if date_obj.month == Datemonth:    
            sum+=i['Amount']
    print(f"Сумма всех расходов за этот месяц - ${sum}")
    return sum

def Limit(total,lim): #Лимит по расходам
    
    if total<lim:
        print("До вашего лимита осталось - $",lim-total)   
    elif total==lim:
        print("Вы достигли лимита")
    else:print("Вы превысили лимит")
        
            






while counter<2:
    description=str(input())
    amount=int(input())
    counter = add(counter, current_date, description, amount, data)
#del_id=int(input())
lim=int(input())
#Delete(data, del_id)
List(data, lim)
Summary_month(data,3,sum)

print(data)

