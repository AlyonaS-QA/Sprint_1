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

def delete_duplicate(tickets):
    distinct_tickets = []
    new_dict_tickets = {}

    for key,value in tickets.items():
        new_list = []
        
        for i in value:
            if i not in distinct_tickets:
                distinct_tickets.append(i)
                new_list.append(i)

        new_dict_tickets[key] = new_list

    return new_dict_tickets

def tickets_by_type(types,tickets):
    new_tickets = delete_duplicate(tickets)
    tickets_by_type = {}
    for key in types.keys():
        tickets_by_type[key] = new_tickets.get(key)
    return tickets_by_type