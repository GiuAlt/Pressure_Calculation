# Pressure_Calculation

**AFM-based intracellular pressure estimation from force-distance indentation curves**

Cells maintain internal hydrostatic and osmotic pressure that influences their mechanical response to indentation. This pipeline estimates intracellular pressure from AFM approach curves by calculating the force exerted over the spherical cap contact area at a defined indentation depth — providing a per-cell pressure readout (Pa) across experimental conditions.

---

## Pipeline overview

```
.jpk-force files
        │
        ▼
 P_Dataread.py                  ← Load raw AFM data, extract approach segments,
 (data ingestion)                  baseline correction, compile into DataFrame
        │
        ├──► P_PressureCalculation.py      ← Manual contact point selection,
        │                                     pressure calculation per curve
        │
        ├──► P_PressureCalculationAuto.py  ← Automated contact point detection,
        │                                     batch pressure calculation
        │
        └──► P_ResultsPlotting.py          ← Pressure distributions per condition
```

---

## Scripts

| Script | Description |
|---|---|
| `P_Dataread.py` | Reads `.jpk-force` files. Extracts height and vDeflection from the approach segment. Converts to force (nN) and tip-sample distance (µm). Applies baseline correction and compiles all curves into a labelled DataFrame (cell type, treatment, timepoint, cell number). |
| `P_PressureCalculation.py` | Manual workflow: the contact point is identified interactively from the force-distance curve. Pressure is calculated as `p = F / A` where `A = 2πRδ` is the spherical cap contact area (tip radius `R`, indentation depth `δ`). Outputs pressure in Pa per curve. |
| `P_PressureCalculationAuto.py` | Automated version: contact point is detected algorithmically (force threshold crossing), enabling batch processing across all curves without manual intervention. |
| `P_ResultsPlotting.py` | Visualises pressure distributions per condition using box plots and statistical comparisons across cell types, drug treatments, and timepoints. |

---

## Methods

**Pressure estimation:** At a defined indentation depth `δ`, the AFM tip contacts the cell over a spherical cap area approximated as:

```
A = 2π · R · δ
```

where `R` is the indenter tip radius (µm). The pressure is then:

```
p = F / A
```

where `F` (nN) is the force measured at indentation depth `δ`, and the result is expressed in Pa. This approach captures the cell's resistance to local deformation as a pressure readout rather than an elastic modulus, making it sensitive to contributions from intracellular pressure (hydrostatic, osmotic) alongside cortical tension.

**Contact point detection:** In the manual script, contact point `CPx` is identified as the tip-sample distance at which the deflection signal first exceeds a defined force threshold. An automated threshold-based approach is implemented in `P_PressureCalculationAuto.py` for high-throughput processing.

**Parameters:** Tip radius `R = 2.5 µm`, indentation depth `δ = 0.5 µm` (set to match spherical bead geometry and avoid nuclear contributions). Poisson's ratio `ν = 0.5` assumed for incompressible cell behaviour.

---

## Setup

```bash
git clone https://github.com/GiuAlt/Pressure_Calculation.git
cd Pressure_Calculation
pip install jpkfile numpy pandas scipy matplotlib seaborn
```

> **Note:** Raw `.jpk-force` data files are not included. Set the working directory in `P_Dataread.py` and adjust tip radius `R` and indentation depth `δ` to match your probe geometry. The `All` DataFrame produced by `P_Dataread.py` is used as input to the calculation scripts.

---

## Context

Developed during my PhD in Biophysics at ETH Zurich to characterise intracellular pressure differences across cancer cell lines and drug treatment conditions. Used alongside Young's modulus measurements (see [Hertz_Fits](https://github.com/GiuAlt/Hertz_Fits)) and membrane tether force analysis (see [Tethers_Extraction](https://github.com/GiuAlt/Tethers_Extraction)) to build a comprehensive picture of cell mechanical phenotype.

---

*Giulia Ammirati · [github.com/GiuAlt](https://github.com/GiuAlt) · ETH Zurich, 2024*
