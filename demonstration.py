from submarine import Submarine, Crewmate, Captain, Engineer, WeaponsSpecialist, Operator

team = [Crewmate(name="Джордж Мартін"),
        Captain(name="Пол Маккартні", experience=10),
        Engineer(name="Джон Леннон", speciality="Електрик"),
        Engineer(name="Стюарт Саткліфф", speciality="Механік"),
        Operator(name="Джордж Гаррісон", speciality="Навігація"),
        Operator(name="Чарльз Ньюбі"),
        WeaponsSpecialist(name="Рінго Старр", speciality="Торпедні установки"),
        WeaponsSpecialist(name="Піт Бест", speciality="Протикорабельні ракети")]

submarine = Submarine("Yellow Submarine", team,fuel_level=2, energy_reserve=20, max_speed=36,
                       max_depth=850, max_power=1000, scan_range=5)
submarine.info_main()

print("\nДемонстрація роботи енергосистеми:\n")
submarine.info_energy()
submarine.power_supply_system.start_reactor()
submarine.power_supply_system.add_fuel(-1)
submarine.power_supply_system.add_fuel(50)
submarine.power_supply_system.fill_reserve()
submarine.power_supply_system.start_reactor()
submarine.info_energy()
submarine.power_supply_system.fill_reserve()

print("\nДемонстрація руху (системи пропульсії та керування):\n")
submarine.power_supply_system.standby_reactor()
submarine.info_movement()
submarine.start_engine()
submarine.power_supply_system.start_reactor()
submarine.start_engine()
submarine.set_course(40)
submarine.set_depth(300)
submarine.set_speed(50)
submarine.set_speed(30)
submarine.info_movement()
submarine.control_system.maneuver("уникнути зіткнення")
submarine.control_system.maneuver("тест")
submarine.drift()
submarine.info_movement()

print("\nДемонстрація системи навігації:\n")
submarine.power_supply_system.standby_reactor()
submarine.navigation_system.view_location()
submarine.navigation_system.scan_passive_sonar()
submarine.navigation_system.scan_active_sonar()
submarine.enable_active_sonar()
submarine.power_supply_system.start_reactor()
submarine.enable_active_sonar()
submarine.navigation_system.scan_active_sonar()
submarine.navigation_system.get_target_location()

print("\nДемонстрація системи зв'язку:\n")
submarine.power_supply_system.standby_reactor()
submarine.communication_system.alert_team('We all live in a yellow submarine!')
submarine.communication_system.report_to_hq()
submarine.communication_system.switch_silent_mode()
submarine.enable_communication()
submarine.power_supply_system.start_reactor()
submarine.enable_communication()
submarine.communication_system.alert_team('We all live in a yellow submarine!')
submarine.communication_system.report_to_hq()

print("\nДемонстрація системи озброєння:\n")
submarine.info_arms()
submarine.weapon_system.load_missiles(2)
print("Завантажено дві ракети:")
submarine.info_arms()
submarine.weapon_system.lock_on_target(submarine.navigation_system.get_target_location())
submarine.weapon_system.fire_torpedo()
submarine.weapon_system.fire_missile()
submarine.weapon_system.fire_missile()
submarine.info_arms()

print("\nДемонстрація системи життєзабезпечення:\n")
submarine.life_support_system.view_status()
submarine.life_support_system.switch_vent_mode()
submarine.life_support_system.analyze_air_quality()
submarine.life_support_system.check_air_quality()
submarine.life_support_system.view_status()

print("\nДемонстрація системи пожежної безпеки:\n")
submarine.enable_fire_safety()
submarine.fire_safety_system.detect_fire()
submarine.fire_safety_system.set_fire()
submarine.fire_safety_system.detect_fire()
submarine.fire_safety_system.extinguish()
submarine.fire_safety_system.deactivate()
