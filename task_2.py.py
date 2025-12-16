salary = 5000  # Ежемесячная зарплата
spend = 6000  # Траты за первый месяц
months = 10  # Количество месяцев, которое планируется протянуть без долгов
increase = 0.03  # Ежемесячный рост цен

# Инициализируем необходимую подушку безопасности
money_capital_needed = 0

# Пройдем по всем 10 месяцам
current_spend = spend
for month in range(months):
    # Рассчитываем недостачу в текущем месяце
    shortage = current_spend - salary
    if shortage > 0:
        money_capital_needed += shortage

    # Увеличиваем расходы на следующий месяц
    current_spend *= (1 + increase)

# Округляем до целого числа
money_capital_needed = round(money_capital_needed)

print(f"Подушка безопасности, чтобы протянуть {months} месяцев без долгов:", money_capital_needed)