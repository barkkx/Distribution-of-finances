import json
import argparse 


def add_expeses(budget, expenses):
    description = input("Введите описание траты(на что вы потратили деньги): ").strip()
    amount = float(input("Введите кол-во потраченных денег: "))
    if amount > budget:
        print(
            "Не можем добавить трату, кол-ва ваших денег не хватает, сначала укажите ваш точный бюджет\n"
        )
        return budget

    expenses.append({"description": description, "amount": amount})

    print(f"Добавлена трата: {description}, потрачено: {float(amount)}\n")
    return budget - amount


def get_total_expenses(expenses, ):
    total_expenses = []
    for expense in expenses:
        total_expenses.append(expense["amount"])
    return sum(total_expenses)


def save_budget_details(first_budget, budget, expenses, filepath):
    

    budget_details = {
        "first_budget": first_budget,
        "budget": budget,
        "expenses": expenses,
    }

    with open(filepath, 'w') as file:
        json.dump(budget_details, file, ensure_ascii=False, indent=4)


def load_budget_data(filepath):
    try:
        with open(filepath, "r") as file:
            budget_details = json.load(file)

        first_budget = budget_details["first_budget"]
        expenses = budget_details["expenses"]
        budget = budget_details["budget"]

        return first_budget, expenses, budget

    except (FileNotFoundError, json.JSONDecodeError):
        return None, None, None


def update_budget(budget, added_balance):
    new_budget = float(input("Введите кол-во денег: "))
    added_balance += new_budget
    budget += new_budget
  
    if added_balance >= 0:
        print(f"Добавлено денег: {added_balance}")
    else:
        print(f"Высчитали денег: {added_balance}")
    print(f"Обновленный бюджет: {budget}")
    print()
    return budget, added_balance


def show_budget_details(first_budget, budget, expenses, total_expenses, added_balance):
    print(f"""Изначально было денег: {first_budget}
Траты:""") 
    for expense in expenses:
        print(f"- {expense["description"]}: {expense["amount"]}""")
    print(f"""Всего потрачено: {total_expenses}
Добавлено к балансу: {added_balance}
Текущий баланс: {budget}\n""")


def init_question(budget, first_budget, expenses, added_balance, filepath):
    while True:
        choice = int(input("""Чтобы вы хотели сделать?
1. Добавить траты
2. Обновить бюджет
3. Показать кол-во оставшихся денег
4. Выйти
Ваш выбор 1/2/3/4: """))
        
        if choice == 1:
            budget = add_expeses(budget, expenses)
            print()
        elif choice == 2:
            budget, added_balance = update_budget(budget, added_balance) 
            print()
        elif choice == 3:
            total_expenses = get_total_expenses(expenses)
            show_budget_details(first_budget, budget, expenses, total_expenses, added_balance)
            print()
        elif choice == 4:
            print()
            save_budget_details(first_budget, budget, expenses, filepath)
            print("Выход")
            break 

            
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--filepath", default='budget_details.json', help="Введите путь к файлу", required=False)
    args = parser.parse_args()
    filepath = args.filepath
    
    print("Добро пожаловать, здесь вы сможете отслеживать ваши финансы\n")
    
    first_budget, expenses, budget = load_budget_data(filepath)
    added_balance = 0

    if first_budget and expenses and budget is not None:    
        print(f"Бюджет: {budget}")
        print("Траты:") 
        for expense in expenses:
            print(f"- {expense["description"]}: {expense["amount"]}""")
        print(f"Изначально денег: {first_budget}\n")
        init_question(budget, first_budget, expenses, added_balance, filepath)
    elif first_budget == 0:
        initial_budget = float(input("Пожалуйста введите именщееся у вас кол-во денег: "))
        budget = initial_budget 
        first_budget = budget
        expenses = []
        init_question(budget, first_budget, expenses, added_balance, filepath)  
    else:
        initial_budget = float(input("Пожалуйста введите именщееся у вас кол-во денег: "))
        budget = initial_budget 
        first_budget = budget
        expenses = []
        init_question(budget, first_budget, expenses, added_balance, filepath)


if __name__ == "__main__":
    main()