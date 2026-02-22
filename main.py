import matplotlib.pyplot as plt
import numpy as np

# --- Part 1: CGPA Calculator ---

def get_grade_point(marks: float) -> float:
    '''
    Calculates grade point from marks. 
    '''

    if marks >= 80: return 4.0
    elif marks >= 75: return 3.75
    elif marks >= 70: return 3.5
    elif marks >= 65: return 3.25
    elif marks >= 60: return 3.0
    elif marks >= 55: return 2.75
    elif marks >= 50: return 2.5
    elif marks >= 45: return 2.25
    elif marks >= 40: return 2.0
    else: return 0.0

def calculate_gpa(courses: list) -> tuple:
    total_points = 0.0
    total_credits = 0.0
    for course in courses:
        gp = get_grade_point(course['marks'])
        total_points += (gp * course['credit'])
        total_credits += course['credit']
    
    gpa = round(total_points / total_credits, 2) if total_credits > 0 else 0.0
    return (gpa, total_credits)

# Part 2 : Study Efficiency

def calculate_effective_hours(hours: float) -> float:
    if hours <= 4:
        return hours
    else:
        effective = 4 - 0.5 * (hours - 4)
        return max(effective, 0.0)

def get_study_analysis(hours_list: list) -> dict:
    effective_list = [calculate_effective_hours(h) for h in hours_list]
    return {
        'total_actual_hours': sum(hours_list),
        'total_effective_hours': sum(effective_list),
        'most_productive_day': effective_list.index(max(effective_list)) + 1
    }

# Part 3: Energy Modeling

def calculate_energy(hours: float, k: float, a: float, h: float) -> float:
    energy = k + a * (hours - h)**2
    return max(energy, 0.0)

def get_energy_analysis(hours_list: list, k: float, a: float, h: float) -> dict:
    energies = [calculate_energy(h, k, a, h_opt) for h in hours_list for h_opt in [h]] # h_opt to avoid shadowing
    # Refined for clarity:
    energies = [calculate_energy(hr, k, a, h) for hr in hours_list]
    return {
        'energies': energies,
        'max_energy_day': energies.index(max(energies)) + 1,
        'min_energy_day': energies.index(min(energies)) + 1
    }

def plot_energy_graph(hours_list: list, k: float, a: float, h: float, output_path: str = 'energy_graph.png') -> None:
    
    x = np.linspace(0, 8)
    y = [calculate_energy(val, k, a, h) for val in x]
    
    # 2. Calculate points for actual days
    y_days = [calculate_energy(val, k, a, h) for val in hours_list]
    
    plt.plot(x, y, label='Energy Curve', color='blue', alpha=0.7)
    plt.scatter(hours_list, y_days, color='red', zorder=5, label='Study Days')
    
    plt.title("Mental Energy Model During Fasting")
    plt.xlabel("Hours Studied")
    plt.ylabel("Energy Level")
    plt.legend()
    plt.savefig(output_path)

# Main Function

def main():

    hours_list = [2, 3, 4, 5, 6, 4, 3]
    k, a, h_opt = 100, -8, 3
    
    # CGPA Calculator

    courses = []
    for i in range(5):
        m = float(input(f"Enter marks for course {i+1}: "))
        c = float(input(f"Enter credits for course {i+1}: "))
        courses.append({'marks': m, 'credit': c})
    
    gpa, total_credits = calculate_gpa(courses)
    print(f"CGPA: {gpa}, Credits: {total_credits}")
        
    study_data = get_study_analysis(hours_list)
    energy_data = get_energy_analysis(hours_list, k, a, h_opt)
    print(f"Total Hours: {sum(hours_list)}")
    print(f"Total Effective Hours: {study_data['total_effective_hours']}")
    print(f"Most Productive Day: {study_data['most_productive_day']}")
    
    print(f"Max Energy Day: {energy_data['max_energy_day']}")
    plot_energy_graph(hours_list, k, a, h_opt)

if __name__ == '__main__':
    main()