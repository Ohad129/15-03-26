def get_average_grade(grades: dict) -> float:
    '''

    :param grades: {<name>: <grade>}
    :return: average grade of all students
    '''
    num_list = []
    for i in grades.values():
        num_list.append(i)
    return sum(num_list) / len(num_list)
    pass

grades = {"Tom":80, "Anna":95, "John":70, "Sara":85}
print(get_average_grade(grades))