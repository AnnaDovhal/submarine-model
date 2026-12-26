from time import sleep
from random import randint, uniform

class PowerSupplySystem:
    """Клас, що описує систему енергопостачання підводного човна
    Аргументи: рівень палива (1% - 100%), рівень запасів енергії (1% - 100%)
    """
    def __init__(self, fuel_level = 0, energy_reserve = 100):
        if not 0 <= fuel_level <= 100:
            print("Некоректний рівень палива. Встановлення значення 0%.")
            fuel_level = 0
        
        if not 0 <= energy_reserve <= 100:
            print("Некоректний рівень запасів енергії. Встановлення значення 100%.")
            energy_reserve = 100
        
        self.reactor_state = 0  # Режим роботи реактора (1 - працює, 0 - режим очікування)
        self.fuel_level = fuel_level
        self.energy_reserve = energy_reserve

    def start_reactor(self):
        """Увімкнення реактора."""
        if self.reactor_state == 1 and self.fuel_level >= 5:
            print('Реактор вже перебуває у стані роботи!')
        elif self.fuel_level < 5:
            print('Недостатньо палива, щоб запустити реактор!')
        else:
            self.fuel_level -= 5
            if self.fuel_level <= 20:
                print('Закінчується пальне.')
            sleep(0.2)
            print('Реактор запущено!')
            self.reactor_state = 1
        return self.reactor_state

    def standby_reactor(self):
        """Переведення реактора в режим очікування."""
        if self.reactor_state == 0:
            print('Реактор вже перебуває у стані очікування!')
        else:
            sleep(0.2)
            print('Реактор переведено в режим очікування!') 
            self.reactor_state = 0
        return self.reactor_state

    def fill_reserve(self):
        '''Поповнення заряду резервних батарей.'''
        if self.reactor_state:
            sleep(1)
            self.energy_reserve = 100
            print('Резервні аккумулятори заряджено.')
        else:
            print('Для того, щоб поповнити резерв, спочатку запустіть реактор!')
        return self.energy_reserve

    def check_reactor_status(self, msg = True):
        """Перевірка режиму роботи реактора."""
        mode = 'режимі очікування' if self.reactor_state == 0 else 'звичайному режимі'
        if msg: print(f'Реактор працює в {mode}.')
        return self.reactor_state

    def add_fuel(self, fuel = 20):
        """Додавання палива у реактор."""
        if not 0 < fuel <= 100:
            print("Некоректний рівень палива. Встановлення значення за умовчанням (20%).")
            self.fuel_level = 20
        elif fuel + self.fuel_level >= 100:
            self.fuel_level = 100
        else:
            self.fuel_level += fuel
        return self.fuel_level

    def check_fuel_level(self, msg = True):
        """Перевірка рівня палива (у відсотках)."""
        if msg: print(f'Реактор заправлено на {self.fuel_level} % від загального обсягу.')
        return self.fuel_level
    
    def check_reserve_energy(self, msg = True):
        """Перевірка резервів енергії."""
        if msg: print(f'Резервні аккумулятори заряджені на {self.energy_reserve} %.')
        return self.energy_reserve

class ControlSystem:
    """Клас, що описує систему керування підводного човна
    Аргументи: максимальна швидкість(у вузлах), максимальна глибина(у метрах)
    """
    def __init__(self, max_speed = 35, max_depth = 800):
        self.speed = 0
        self.max_speed = max_speed
        self.direction = 0 # Напрямок руху в градусах (0 - прямий напрямок)
        self.depth = 0
        self.max_depth = max_depth

    def adjust_direction(self, direction):
        """Метод для керування напрямком."""
        if isinstance(direction, (int, float)):
            self.direction = direction % 360
            print(f"Змінено напрямок руху на {self.direction} градусів.")
        else:
            print("Неправильний напрямок. Приймаються значення у градусах (цілі або десяткові числа).")

    def adjust_speed(self, speed):
        """Метод для регулювання швидкості."""
        if isinstance(speed, (int, float)) and speed >= 0:
            if speed > self.max_speed:
                speed = self.max_speed
            self.speed = speed
            print(f"Змінено швидкість руху на {speed}.")
        else:
            print("Швидкість повинна бути невід'ємним числом.")

    def maneuver(self, action):
        """Метод для виконання маневрів."""
        if self.speed > 0:
            if action in ["уникнути зіткнення", "ухилитись від атаки", "ухилитись від міни"]:
                print(f"Виконано маневр: {action}.")
            else:
                print("Неправильний маневр. Приймаються значення: 'уникнути зіткнення', 'ухилитись від атаки', 'ухилитись від міни'.")
        else:
            print("Спочатку розпочніть рух!")

    def adjust_depth(self, depth):
        """Метод для регулювання глибини."""
        if isinstance(depth, (int, float)) and depth >= 0:
            if depth > self.max_depth:
                depth = self.max_depth
            self.depth = depth
            print(f"Змінено глибину на {depth} метрів.")
        else:
            print("Глибина повинна бути невід'ємним числом.")

    def current_state(self):
        """Метод для перегляду поточної швидкості та глибини."""
        print(f"Поточна швидкість: {self.speed} вузлів, Поточна глибина: {self.depth} метрів, Поточний напрямок: {self.direction}") 
 
class PropulsionSystem:
    """Клас, що описує систему пропульсії підводного човна
    Аргументи: максимальна потужність двигунів
    """
    def __init__(self, max_power=1000):
        self.max_power = max(max_power, 0)
        self.power = 0
        self.direction = 0  # Напрямок тяги в градусах, 0 - прямий напрямок
        self.state = 0  # Режим роботи двигунів (1 - працюють, 0 - відключені)

    def start_engine(self):
        """Метод для запуску двигуна."""
        if self.state == 0:
            print("Двигун запущено.")
            self.state = 1
        else:
            print("Двигун вже запущено.")

    def stop_engine(self):
        """Метод для зупинки двигуна."""
        if self.state == 1:
            print("Двигун зупинено.")
            self.state = 0
            self.power = 0
        else:
            print("Двигун вже зупинено.")

    def increase_power(self, amount):
        """Метод для збільшення потужності."""
        if self.state == 1:
            self.power = min(self.power + amount, self.max_power)
            print(f"Потужність збільшена до {self.power}.")
        else:
            print("Двигун не запущено. Спочатку запустіть двигун.")

    def decrease_power(self, amount):
        """Метод для зменшення потужності."""
        if self.state == 1:
            self.power = max(0, self.power - amount)
            print(f"Потужність зменшена до {self.power}.")
        else:
            print("Двигун не запущено. Спочатку запустіть двигун.")

    def change_direction(self, angle):
        """Метод для зміни напрямку тяги."""
        if self.state == 1:
            self.direction = angle % 360
            print(f"Напрямок тяги змінено на {self.direction} градусів.")
        else:
            print("Двигун не запущено. Спочатку запустіть двигун.")

    def drift(self):
        """Метод для дрейфу."""
        if self.state == 1:
            print("Починається дрейф...")
            self.decrease_power(self.power)
        else:
            print("Двигун не запущено. Спочатку запустіть двигун.")

    def status(self):
        """Метод для виведення статусу."""
        state_str = "Запущено" if self.state == 1 else "Зупинено"
        print(f"Стан: {state_str}, Потужність: {self.power}, Напрямок: {self.direction}")

class NavigationSystem:
    """Клас, що описує систему навігації підводного човна
    Аргументи: активний сонар (ввімкнений / вимкнений), дальність роботи сонарів
    """
    def __init__(self, active_sonar = False, scan_range = 5):
        self.active_sonar = bool(active_sonar)
        self.scan_range = min(max(1, scan_range), 20)
        self.latitude = uniform(-5, 50)
        self.longitude = uniform(150, 180)

    def view_location(self):
        print(f'Координати підводного човна: {self.latitude:.3f}, {self.longitude:.3f}')
        return (self.latitude, self.longitude)

    def get_target_location(self):
        """Метод для отримання локації для ворожої цілі."""
        if not self.active_sonar:
            print('Щоб отримати координати цілі, необхідно включити активний сонар!')
            return self.active_sonar
        target_latitude = self.latitude + uniform(-3,3)
        target_longitude = self.longitude + uniform(-4,4)
        print(f'Ціль знаходиться за координатами {target_latitude:.3f}, {target_longitude:.3f}.')
        return (target_latitude, target_longitude)
    
    def switch_active_sonar(self):
        """Метод для зміни режиму активного сонару."""
        self.active_sonar = not self.active_sonar
        return self.active_sonar

    def scan_active_sonar(self):
        """Метод для сканування активним сонаром."""
        if not self.active_sonar:
            print('Перед використанням активного сонару, необхідно перевести його в робочий режим!')
            return self.active_sonar
        sleep(1)
        targets = randint(1, 4)
        print(f'При скануванні активним сонаром було виявлено {targets} цілі в радіусі {self.scan_range} км.')
        return targets

    def scan_passive_sonar(self):
        """Метод для сканування пасивним сонаром."""
        sleep(2)
        obstacle = randint(1, 4)
        print(f'При скануванні пасивним сонаром було виявлено {obstacle} перешкоди в радіусі {self.scan_range} км.')
        return obstacle

class LifeSupportSystem:
    """Клас, що описує систему життєзабезпечення підводного човна
    Аргументи: кількість членів екіпажу
    """
    def __init__(self, crew_size = 5):
        self.crew_size = crew_size
        self.air_quality_status = ""
        self.ventilation_mode = 0 # Режим роботи вентиляції (1 - активний, 0 - пасивний)
    
    def analyze_air_quality(self):
        """Перевірка якості повітря на судні."""
        print(f"Проводиться аналіз якості повітря на підводному човні.")
        air_quality = uniform(50,100)
        if self.air_quality_status == "":
            air_quality = 50
        if air_quality >= 85:
            self.air_quality_status = "Чудове повітря"
        elif air_quality >= 65:
            self.air_quality_status = "Нормальне повітря"
        else:
            self.air_quality_status = "Потрібно очистити повітря"
        return self.air_quality_status

    def check_air_quality(self):
        """Якість повітря на човні."""
        if self.air_quality_status == "":
            self.analyze_air_quality()
        print(f'Стан - {self.air_quality_status}')
        return self.air_quality_status

    def switch_vent_mode(self):
        """Переключити режим вентиляції. (0 - пасивний, 1 - активний)"""
        self.ventilation_mode = 1 - self.ventilation_mode
        if self.ventilation_mode == 1:
            self.air_quality_status = "Нормальне повітря"
        return self.ventilation_mode

    def view_status(self):
        """Відображає статус повітря для екіпажу."""
        if self.air_quality_status == "":
            self.analyze_air_quality()
        air_status = self.air_quality_status

        ventilation_status = "Активний режим" if self.ventilation_mode == 1 else "Пасивний режим"

        print(f"Кількість членів екіпажу: {self.crew_size}")
        print(f"Якість повітря: {air_status}")
        print(f"Режим вентиляції: {ventilation_status}")

class CommunicationSystem:
    """Клас, що описує систему зв'язку підводного човна
    Аргументи: чи увімкнений тихий режим
    """
    def __init__(self, silent_mode=False):
        self.is_active = False
        self.silent_mode = bool(silent_mode) 

    def alert_team(self, message):
        """Повідомляє екіпаж підводного човна."""
        if self.is_active:
            print('Увага екіпаж!')
            print(message)
        else:
            print("Система зв'язку не працює.")

    def report_to_hq(self):
        """Повідомляє штаб про стан завдання."""
        if self.is_active:
            print('Інформацію передано в штаб.')
        else:
            print("Система зв'язку не працює.")

    def switch_silent_mode(self):
        """Перемикає тихий режим увімкнено/вимкнено."""
        self.silent_mode = not self.silent_mode
        return self.silent_mode
    
    def activate(self):
        """Активує систему зв'язку, якщо вона неактивна."""
        if not self.is_active:
            self.is_active = True
            print("Система зв'язку активована.")
        else:
            print("Система зв'язку вже активована.")

    def deactivate(self):
        """Деактивує систему зв'язку, якщо вона активна."""
        if self.is_active:
            self.is_active = False
            print("Система зв'язку деактивована.")
        else:
            print("Система зв'язку вже деактивована.")

class WeaponSystem:
    """Клас, що описує систему озброєння підводного човна
    Аргументи: кількість споряджених торпед, кількість споряджених ракет
    """
    def __init__(self, torpedoes=0, missiles=0):
        self.torpedoes = torpedoes
        self.missiles = missiles

    def load_torpedoes(self, amount = 1):
        """Завантажити торпеди."""
        self.torpedoes += amount

    def load_missiles(self, amount = 1):
        """Завантажити ракети."""
        self.missiles += amount

    def lock_on_target(self, coordinates):
        """Наведення на ціль."""
        if (-10 < coordinates[0] < 55) and (140 < coordinates[1] < 190):
            print(f'Зброю наведено на ціль за координатами {coordinates[0]:.3f}, {coordinates[1]:.3f}')
        else:
            print('Неможливо навестися на задані координати!')
            
    def fire_torpedo(self):
        """Випустити торпеду."""
        if self.torpedoes > 0:
            self.torpedoes -= 1
            print("Торпеда випущена!")
        else:
            print("Немає торпед для запуску.")

    def fire_missile(self):
        """Випустити ракету."""
        if self.missiles > 0:
            self.missiles -= 1
            print("Ракета випущена!")
        else:
            print("Немає ракет для запуску.")

    def check_ammo(self):
        """Перевірити кількість боєприпасів."""
        print(f"Торпеди: {self.torpedoes}, Ракети: {self.missiles}")

class FireSafetySystem:
    """Клас, що описує систему пожежної безпеки підводного човна"""
    def __init__(self):
        self.fire_detection = False
        self.is_on_fire = False

    def activate(self):
        """Активація системи пожежної безпеки на судні."""
        if not self.fire_detection:
            self.fire_detection = True
            print('Система виявлення пожежі активована!')
        else:
            print('Система вже активована!')
        return self.fire_detection

    def deactivate(self):
        """Деактивація системи пожежної безпеки на судні."""
        if self.fire_detection:
            self.fire_detection = False
            print('Система виявлення пожежі деактивована!')
        else:
            print('Система вже деактивована!')
        return self.fire_detection
    
    def detect_fire(self):
        """Виявлення пожежі на судні."""
        if self.fire_detection:
            if self.is_on_fire:
                print('Виявлена пожежа!')
            else:
                print('Пожежі немає.')
        else:
            print('Спочатку активуйте систему виявлення пожежі.')
        return self.is_on_fire

    def extinguish(self):
        """Пожежогасіння."""
        if self.fire_detection:
            if self.is_on_fire:
                print('Пожежу ліквідовано!')
                self.is_on_fire = False
            else:
                print('Наразі немає пожежі для загашення.')
        else:
            print('Спочатку активуйте систему виявлення пожежі.')
        return self.is_on_fire

    def set_fire(self):
        """Штучний підпал для перевірки роботи системи пожежної безпеки."""
        self.is_on_fire = True

if __name__ == "__main__":
    
    power_system = PowerSupplySystem(fuel_level = 60, energy_reserve = 70)
    print("1. Початковий стан системи:")
    power_system.check_fuel_level()
    power_system.check_reactor_status()
    print("\n2. Запуск реактора:")
    power_system.start_reactor()
    power_system.check_reactor_status()
    print("\n3. Переведення реактора в режим очікування:")
    power_system.standby_reactor()
    power_system.check_reactor_status()
    print("\n4. Додавання палива:")
    power_system.add_fuel(30)
    power_system.check_fuel_level()
    print("\n5. Перевірка рівня запасів енергії:")
    power_system.fill_reserve()
    power_system.check_reserve_energy()
    print("\n6. Запуск реактора для поповнення запасів енергії:")
    power_system.start_reactor()
    power_system.fill_reserve()
    power_system.check_reserve_energy()
    print("\n7. Додавання палива:")
    power_system.add_fuel(80)
    power_system.check_fuel_level()
    print()
    control_system = ControlSystem()
    control_system.adjust_speed(-25)
    control_system.adjust_speed(20)
    control_system.adjust_depth(200)
    control_system.adjust_direction(45)
    control_system.maneuver("уникнути зіткнення")
    control_system.current_state()
    print()
    propulsion_system = PropulsionSystem()
    propulsion_system.start_engine()
    propulsion_system.increase_power(30)
    propulsion_system.change_direction(45)
    propulsion_system.drift()
    propulsion_system.status()
    propulsion_system.decrease_power(10)
    propulsion_system.stop_engine()
    print()
    nav = NavigationSystem(active_sonar=False, scan_range=30)
    nav.view_location()
    nav.scan_passive_sonar()
    nav.scan_active_sonar()
    nav.switch_active_sonar()
    nav.scan_active_sonar()
    print()
    life_support = LifeSupportSystem()
    life_support.check_air_quality()
    print("\nПереключення режиму вентиляції:")
    life_support.switch_vent_mode()
    life_support.check_air_quality()
    life_support.view_status()
    print()
    weapon_system = WeaponSystem()
    weapon_system.load_torpedoes(3)
    weapon_system.load_missiles(2)
    weapon_system.lock_on_target((50,150))
    weapon_system.fire_torpedo()
    weapon_system.fire_missile()
    weapon_system.check_ammo()
    print()
    fire_system = FireSafetySystem()
    fire_system.activate()
    fire_system.detect_fire()
    fire_system.set_fire()
    fire_system.detect_fire()
    fire_system.extinguish()
    fire_system.deactivate()
    