# Resource-Efficient Emulation of Majorana Zero Modes on a Superconducting Trijunction

This repository contains code to emulate the braiding of Majorana zero modes (MZMs) on a superconducting trijunction using qubits. We implement and compare two complementary approaches:

- **Braiding-operator / circuit-based protocol**  
  Construction of the braid unitary from Majorana operators, mapped to qubits via a Majorana–to–Pauli (Jordan–Wigner–style) transformation. The code includes numerical checks of the single-braid operator and its action on relevant states.

- **Adiabatic time-dependent protocol**  
  Simulation of a time-dependent Hamiltonian that moves effective MZMs around the trijunction via controlled parameter ramps, with fidelity tracking throughout the braid.

The project focuses on **resource efficiency** for realistic superconducting (e.g., transmon/ECR) architectures:
- Circuit synthesis for the braid unitary and decomposition into native two-qubit gates
- Circuit depth vs. number of time steps and braid segments
- Fidelity vs. resource trade-offs (e.g., depth, number of ramps, truncations)

## Main features

- Trijunction Hamiltonian and Majorana network construction
- Braiding-operator construction and numerical verification
- Adiabatic evolution driver and fidelity calculation
- Plotting scripts for
  - Circuit depth vs. time steps
  - Fidelity vs. Timesteps

## Intended use

This code is intended as a research tool to:
- Prototype and benchmark Majorana braiding protocols on gate-based quantum hardware
- Explore depth/fidelity trade-offs for resource-efficient MZM emulation
- Reproduce figures and results for our accompanying manuscript

> If you use this code in academic work, please consider citing the associated paper on resource-efficient MZM trijunction emulation (preprint / reference to be added).
