# Rotor strength check

`rotor_spin.py` spins one rotor stage in a finite element model (Gmsh for the mesh, CalculiX `ccx` to solve) and prints the stress in the plastic and across the printed layers.

    python rotor_spin.py stage.step 25 930 pin 2.2

The numbers are the height of a stage in mm, its speed in rad/s and the mesh size in mm. `pin` holds the blade tops as the glue does, `free` leaves them loose. 930 rad/s is a gust of 180 km/h and 620 rad/s is 120 km/h, if the blade tips move at 1.3 times the wind. Export one stage from `../wind_charger.step` as `stage.step` first.

With bonded tops at 930 rad/s: at most 7.5 MPa in all and 6.3 MPa across the layers. With loose tops an earlier shape reached about 40 MPa. We took 7.4 MPa as typical for ASA across the layers at 60 °C, and a poor print may reach only 2.2 MPa.
