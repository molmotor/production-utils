def check_user_input(prompt, minimum=0, maximum=None):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a whole number.")
            continue
        if value < minimum:
            print("Error! Values can't be less than 0.")
            continue
        if maximum is not None and value > maximum:
            print("Error! Defective parts can't be more than parts produced.")
            continue
        return value


def check_another_machine():
    while True:
        answer = input("Check another machine? (yes/no): ").strip().lower()
        if answer == "yes":
            return True
        if answer == "no":
            return False
        print("Please answer yes or no.")


def calculate_defect_rate(parts_produced, defective_parts):
    return defective_parts / parts_produced * 100


def find_highest_defect_rate(defect_rate, highest_defect_rate, highest_machine_num, checked_machines):
    if defect_rate > highest_defect_rate:
        highest_defect_rate = defect_rate
        highest_machine_num = checked_machines
    return highest_defect_rate, highest_machine_num


def calculate_totals(machines):
    total_parts = 0
    total_defective_parts = 0
    for machine in machines:
        total_parts += machine["Parts produced"]
        total_defective_parts += machine["Defective parts"]
    return total_parts, total_defective_parts


def main():
    checked_machines = 0
    highest_defect_rate = -1
    highest_machine_num = None

    machines = []

    while True:
        checked_machines += 1
        parts_produced = check_user_input("Enter the amount of parts the machine produced: ")
        if parts_produced == 0:
            print("No parts produced today, there are no defective parts.")
            defective_parts = 0
            machines.append({"Machine": checked_machines, "Parts produced": 0, "Defective parts": 0})
        else:
            defective_parts = check_user_input(
                "Enter the amount of defective parts: ",
                minimum=0,
                maximum=parts_produced,
            )
            defect_rate = calculate_defect_rate(parts_produced, defective_parts)
            print("Defect rate is:", defect_rate, "%")
            machines.append({"Machine": checked_machines, "Parts produced": parts_produced, "Defective parts": defective_parts})
            highest_defect_rate, highest_machine_num = find_highest_defect_rate(
                defect_rate, highest_defect_rate, highest_machine_num, checked_machines
            )

        if not check_another_machine():
            break

    total_parts, total_defective_parts = calculate_totals(machines)

    print("Summary:")
    print("Machines checked:", checked_machines)
    for machine in machines:
        if machine["Parts produced"] == 0:
            print(f"Machine {machine['Machine']}: no production")
        else:
            print(f"Machine {machine['Machine']}: {machine['Parts produced']} produced, {machine['Defective parts']} defective")
    if highest_machine_num is not None:
        print(f"Highest defect rate: Machine {highest_machine_num} ({highest_defect_rate} %)")
    print("Total parts produced:", total_parts)
    print("Total defective parts:", total_defective_parts)

    if total_parts == 0:
        print("No parts were produced on any machine, so there is no overall defect rate to calculate.")
    else:
        overall_defect_rate = calculate_defect_rate(total_parts, total_defective_parts)
        print("Overall defect rate:", overall_defect_rate, "%")


if __name__ == "__main__":
    main()