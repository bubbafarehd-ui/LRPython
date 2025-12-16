money_capital = 20000  # Подушка безопасности
salary = 5000  # Ежемесячная зарплата
spend = 6000  # Траты за первый месяц
increase = 0.05  # Ежемесячный рост цен

months = 0  # Счетчик месяцев
current_money = money_capital  # Текущий доступный капитал

while True:
    # Бюджет на текущий месяц = текущий капитал + зарплата
    month_budget = current_money + salary

    # Если траты превышают бюджет месяца - пора останавливаться
    if spend > month_budget:
        break

    # Вычитаем траты из капитала
    current_money = month_budget - spend

    # Увеличиваем траты на следующий месяц на 5%
    spend *= (1 + increase)

    # Увеличиваем счетчик месяцев
    months += 1

print("Количество месяцев, которое можно протянуть без долгов:", months)