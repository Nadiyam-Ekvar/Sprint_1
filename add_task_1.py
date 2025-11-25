types = {
    1: 'Блокирующий',
    2: 'Критический',
    3: 'Значительный',
    4: 'Незначительный',
    5: 'Тривиальный'
}

tickets = {
    1: ['API_45', 'API_76', 'E2E_4'],
    2: ['UI_19', 'API_65', 'API_76', 'E2E_45'],
    3: ['E2E_45', 'API_45', 'E2E_2'],
    4: ['E2E_9', 'API_76'],
    5: ['E2E_2', 'API_61']
}

tickets_by_type = {}

seen = set ()

for key in tickets:
    un_tickets = []
    for tk in tickets[key]:
        if tk not in seen:
            un_tickets.append(tk)
            seen.add(tk)
    tickets[key] = un_tickets
    tickets_by_type [types[key]]= un_tickets

print(tickets_by_type)