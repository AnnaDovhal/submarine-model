# Submarine Model | Python & OOP

## Project Overview

This project is an object-oriented model of a submarine. It describes eight onboard systems and a crew with different roles, and runs a scenario that shows how the systems work together.

The project covers the path from system design to code: requirements, structure and behaviour were first described with diagrams, and the model was then written in Python. It was completed as a university project in "Systems Engineering" in 2024.

## Project Objectives

- Break a complex system down into subsystems with clear responsibilities.
- Describe its requirements, structure and behaviour with diagrams.
- Implement the design as Python classes.
- Make the systems depend on each other, as they would on a real vessel.
- Show the finished model in a complete scenario.

## Tools & Technologies

- **Python 3**: standard library only (`random`, `time`)
- **Object-oriented programming**: classes, composition, inheritance, method overriding
- **System modeling diagrams**: structure, requirements, use case, state machine and activity

## System Structure

| Class | Responsibility |
|---|---|
| PowerSupplySystem | Reactor, fuel and reserve batteries |
| ControlSystem | Speed, direction, depth and maneuvers |
| PropulsionSystem | Engine, power and thrust direction |
| NavigationSystem | Location, active and passive sonar |
| LifeSupportSystem | Air quality and ventilation |
| CommunicationSystem | Crew alerts and reports to headquarters |
| WeaponSystem | Ammunition, targeting and launch |
| FireSafetySystem | Fire detection and extinguishing |

`Submarine` combines all eight systems. The crew is described by `Crewmate` and its subclasses `Captain`, `Engineer`, `Operator` and `WeaponsSpecialist`.

![Structure diagram](diagrams/structure_diagram.png)

## Design Diagrams

### Use Cases

![Use case diagram](diagrams/use_case_diagram.png)

### State Machines

![State machine diagram](diagrams/state_machine_diagram.png)

### Activity

![Activity diagram](diagrams/activity_diagram.png)

### Requirements

![Requirements diagram](diagrams/requirements_diagram.png)

## Key Features

- **Composition:** `Submarine` creates and coordinates its systems.
- **Inheritance:** each crew role extends `Crewmate` and overrides `info()`.
- **Dependencies between systems:** the engine, communication, active sonar and fire safety start only when the reactor is running, and course and speed can be set only when the engine is on.
- **Input validation:** speed and depth are limited to maximum values, and invalid fuel or energy levels are replaced with defaults.

## Demonstration

The scenario in `demonstration.py` runs every system of the "Yellow Submarine" in turn, including attempts to start systems while the reactor is off.

### Crew, power supply and movement

![Crew, power supply and movement](screenshots/01_crew_power_movement.png)

### Movement and navigation

![Movement and navigation](screenshots/02_movement_navigation.png)

### Communication, weapons, life support and fire safety

![Communication, weapons, life support and fire safety](screenshots/03_communication_weapons_safety.png)

Coordinates, sonar readings and air quality are partly random, so the output differs between runs.

## How to Run

Requires Python 3, no extra packages needed:

```bash
python demonstration.py
```

## Project Files

- `systems.py`: eight system classes
- `submarine.py`: `Submarine` and the crew classes
- `demonstration.py`: demonstration scenario
- `diagrams/`: design diagrams
- `screenshots/`: output of the demonstration

Comments, program output and diagrams are in Ukrainian.

## Key Takeaways

This project demonstrates the ability to analyze a complex system, describe it with diagrams, and implement it in Python using object-oriented programming.
