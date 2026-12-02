# coding: utf-8
from pathlib import Path

from tanksim.tank import Geometry, Tank
from tanksim.devices import Source, ThresholdDrain
from tanksim.postprocessing import ReadResults
from tanksim.physics import TankPhysicalProperty, SourcePhysicalProperty
from tanksim.simulation import Simulation


def main():
    tank = Tank("TANK")
    tank.set_geometry(Geometry(height=1.0, surface=1.0))
    tank.set_level(level=0.0)

    source = Source(
        name="FEED",
        tank=tank,
        massflow=10.0,
    )
    source.enable()

    trap = ThresholdDrain(
        name="TRAP",
        tank=tank,
        drainage_time=10.0,
        drainage_height=0.0,
        trigger_height=0.8,
    )
    trap.enable()

    simulation = Simulation(tanks=[tank], devices=[source, trap])
    simulation.setup()


    # Variables declaration
    simulation.enable_state_recording(interval=1.0)
    t_max = 300.0

    while simulation.time < t_max:
        # Actions
        dt = simulation.step()

    results = ReadResults()
    results.add_time_evolution(tank, TankPhysicalProperty.LEVEL)
    results.add_time_evolution(tank, TankPhysicalProperty.MASS)
    results.add_time_evolution(source, SourcePhysicalProperty.MASSFLOW)
    results.add_time_evolution(trap, SourcePhysicalProperty.MASSFLOW)
    results.show()

    results.save_pdf()
    cwd = Path.cwd()
    folder = cwd / "examples/8-cyclic_tank_source_and_trap/report.csv"
    results.generate_report(folder)

if __name__ == "__main__":
    main()
