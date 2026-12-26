from systems import CommunicationSystem, ControlSystem, FireSafetySystem, LifeSupportSystem, NavigationSystem, PowerSupplySystem, PropulsionSystem, WeaponSystem

class Submarine:
    """Клас, що описує підводний човен."""
    def __init__(self, name, team, fuel_level=0, energy_reserve=100, max_speed=35, max_depth=800, max_power=1000, 
                    active_sonar=False, scan_range=5, silent_mode=False, torpedoes=0, missiles=0):
                    
        self.model_name = name
        self.team = team

        self.power_supply_system = PowerSupplySystem(fuel_level = fuel_level, energy_reserve = energy_reserve)
        self.control_system = ControlSystem(max_speed = max_speed, max_depth = max_depth)
        self.propulsion_system = PropulsionSystem(max_power=max_power)
        self.navigation_system = NavigationSystem(active_sonar = active_sonar, scan_range = scan_range)
        self.life_support_system = LifeSupportSystem(crew_size=len(team))
        self.communication_system = CommunicationSystem(silent_mode=silent_mode)
        self.weapon_system = WeaponSystem(torpedoes=torpedoes, missiles=missiles)
        self.fire_safety_system = FireSafetySystem()

    def start_engine(self):
        """Метод для запуску двигуна."""
        if self.power_supply_system.reactor_state == 1:
            self.propulsion_system.start_engine()
        else:
            print("Спочатку заживіть судно!")

    def enable_communication(self):
        """Метод для запуску систем зв`язку."""
        if self.power_supply_system.reactor_state == 1:
            self.communication_system.activate()
        else:
            print("Спочатку заживіть судно!")

    def enable_active_sonar(self):
        """Метод для запуску активного сонара."""
        if self.power_supply_system.reactor_state == 1:
            self.navigation_system.switch_active_sonar()
            print("Активний сонар запущено.")
        else:
            print("Спочатку заживіть судно!")

    def enable_fire_safety(self):
        """Метод для запуску систем пожежної безпеки."""
        if self.power_supply_system.reactor_state == 1:
            self.fire_safety_system.activate()
        else:
            print("Спочатку заживіть судно!")

    def set_course(self, angle):
        """Метод для встановлення напряму руху та зміни напрямку тяги."""
        if self.power_supply_system.reactor_state == 1 and self.propulsion_system.state == 1:
            self.control_system.adjust_direction(angle)
            self.propulsion_system.change_direction(angle)
        else:
            print("Спочатку увімкніть двигун!")

    def set_speed(self, speed):
        """Метод для встановлення швидкості та відповідної їй потужності."""
        if self.power_supply_system.reactor_state == 1 and self.propulsion_system.state == 1:
            load = round(speed / self.control_system.max_speed,2)
            power = load * self.propulsion_system.max_power
            self.control_system.adjust_speed(speed)
            shift = self.propulsion_system.power - power
            if shift > 0:
                self.propulsion_system.decrease_power(shift)
            else:
                self.propulsion_system.increase_power(abs(shift))
        else:
            print("Спочатку увімкніть двигун!")

    def set_depth(self, depth):
        """Метод для встановлення глибини"""
        if self.power_supply_system.reactor_state == 1:
            self.control_system.adjust_depth(depth)
        else:
            print("Спочатку увімкніть реактор!")
    
    def drift(self):
        """Метод для дрейфу."""
        if self.power_supply_system.reactor_state == 1 and self.propulsion_system.state == 1:
            self.propulsion_system.drift()
            self.control_system.adjust_speed(5)
        else:
            print("Необхідно заживити судно!")

    def info_main(self):
        """Метод для виведення інформації про судно та екіпаж."""
        print(f'Підводний човен | Модель: {self.model_name}')
        self.life_support_system.view_status()
        for crewmate in self.team:
            print(crewmate.info())
        self.navigation_system.view_location()
    
    def info_energy(self):
        """Метод для виведення інформації стосовно енергії."""
        self.power_supply_system.check_reactor_status()
        self.power_supply_system.check_fuel_level()
        self.power_supply_system.check_reserve_energy()

    def info_movement(self):
        """Метод для виведення інформації стосовно руху."""
        self.control_system.current_state()
        self.propulsion_system.status()

    def info_arms(self):
        """Метод для виведення інформації стосовно озброєння."""
        self.weapon_system.check_ammo()

class Crewmate:
    """Клас, що описує звичайного члена екіпажу.
    Аргумент: ім'я члена екіпажу
    """
    def __init__(self, name):
        self.name = name

    def info(self):
        """Метод для виведення інформації про члена екіпажу."""
        return f'Член екіпажу {self.name:<9}'

class Captain(Crewmate):
    """Клас, що описує капітана екіпажу.
    Аргумент: роки досвіду (більше 5)
    """
    def __init__(self, name, experience = 5):
        super().__init__(name)
        self.experience = max(5, experience)

    def info(self):
        """Метод для виведення інформації про члена екіпажу."""
        return f'{super().info()} | Роль: Капітан | Досвід: {self.experience} років'

class Engineer(Crewmate):
    """Клас, що описує інженера.
    Аргумент: Спеціалізація ('Електрик', 'Механік', 'Зв`язківець' або 'Помічник')
    """
    def __init__(self, name, speciality = 'Помічник'):
        super().__init__(name)
        if speciality in ['Електрик', 'Механік', 'Зв`язківець']:
            self.speciality = speciality
        else:
            self.speciality = 'Помічник'

    def info(self):
        """Метод для виведення інформації про члена екіпажу."""
        return f'{super().info()} | Роль: Інженер-{self.speciality}' 

class Operator(Crewmate):
    """Клас, що описує оператора підводного човна.
    Аргумент: Спеціалізація ('Навігація', 'Керування' або 'Помічник')
    """
    def __init__(self, name, speciality = 'Помічник'):
        super().__init__(name)
        if speciality in ['Навігація', 'Керування']:
            self.speciality = speciality
        else:
            self.speciality = 'Помічник'

    def info(self):
        """Метод для виведення інформації про члена екіпажу."""
        if self.speciality == 'Помічник':
            speciality = '-Помічник'
        else:
            speciality = f' | Спеціалізація системи: {self.speciality}'
        return f'{super().info()} | Роль: Оператор{speciality}'

class WeaponsSpecialist(Crewmate):
    """Клас, що описує фахівця зі зброї.
    Аргумент: Спеціалізація ('Торпедні установки', 'Протикорабельні ракети' або 'Помічник')
    """
    def __init__(self, name, speciality='Помічник'):
        super().__init__(name)
        if speciality in ['Торпедні установки', 'Протикорабельні ракети']:
            self.speciality = speciality
        else:
            self.speciality = 'Помічник'

    def info(self):
        """Метод для виведення інформації про члена екіпажу."""
        if self.speciality == 'Помічник':
            speciality = 'Помічник'
        else:
            speciality = f'Спеціалізація: {self.speciality}'
        return f'{super().info()} | Роль: Фахівець зі зброї | {speciality}'

if __name__ == "__main__":

    crewmate = Crewmate(name="Дмитро")
    print(crewmate.info())
    
    captain = Captain(name="Олександр", experience=10)
    print(captain.info())
    
    engineer1 = Engineer(name="Максим", speciality="Електрик")
    print(engineer1.info())
    engineer2 = Engineer(name="Ілля", speciality="Механік")
    print(engineer2.info())
    
    operator1 = Operator(name="Артем", speciality="Навігація")
    print(operator1.info())
    operator2 = Operator(name="Влад")
    print(operator2.info())
    
    weaponspecialist1 = WeaponsSpecialist(name="Іван", speciality='Торпедні установки')
    print(weaponspecialist1.info())
    weaponspecialist2 = WeaponsSpecialist(name='Петро', speciality='Протикорабельні ракети')
    print(weaponspecialist2.info())
    
    submarine = Submarine('Тестова модель', [crewmate, engineer1, captain]) 
    submarine.info_main()
    submarine.info_energy()
    submarine.info_movement()
    submarine.info_arms()
    submarine.power_supply_system.reactor_state = 1
    submarine.start_engine()
    submarine.enable_active_sonar()
    submarine.enable_communication()
    