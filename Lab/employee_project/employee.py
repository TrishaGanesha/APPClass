def calculate_salary(basic_salary,allowance):
    return basic_salary+allowance
def calculate_bonus(salary,experience):
    if experience>=5:
        return salary*0.10
    