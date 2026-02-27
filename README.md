# Z Boson Mass Reconstruction using CMS Open Data

## Project Overview

This project reconstructs the invariant mass of the Z boson using real data from the CMS experiment at CERN's Large Hadron Collider (LHC).

Using muon pair events (μ⁺ μ⁻), we compute the invariant mass spectrum and observe a clear resonance peak around 91 GeV, corresponding to the Z boson.

This project demonstrates how experimental particle physics data can be analyzed using Python.

---

## Physics Background

The Z boson is a neutral intermediate vector boson that mediates the weak interaction.

It can decay into:
Z⁰ → μ⁺ μ⁻

By combining the four-momentum vectors of oppositely charged muons, we reconstruct the invariant mass using:

m² = (E₁ + E₂)² − |p₁ + p₂|²

If the muons originate from a Z boson decay, the invariant mass should peak near:

m_Z ≈ 91.2 GeV

---

## Methodology

1. Load CMS Open Data (.ROOT file)
2. Extract reconstructed muon data
3. Select events with exactly two oppositely charged muons
4. Construct four-vectors using the `vector` library
5. Compute invariant mass of muon pairs
6. Plot the mass spectrum
7. Zoom near 80–100 GeV region
8. Fit the Z boson peak
9. Calculate mean and standard deviation

---

## Results

- Observed peak near 91 GeV
- Measured mean mass ≈ 90.18 GeV
- Standard deviation ≈ 4.12 GeV

The result is consistent with the theoretical Z boson mass:

m_Z = 91.1876 GeV

---

## Technologies Used

- Python 3.14
- NumPy
- Matplotlib
- Awkward Array
- Uproot
- Vector

---

## 📂 Project Structure

- z_boson_analysis.ipynb
- z_boson_analysis.py
- README.md
- CMS_data.root

## How to Run

1. Install dependencies:
pip install numpy matplotlib awkward uproot vector scipy
2. Open Jupyter Notebook
3. Run 'z_boson_analysis.ipynb'

---

## About the Data

Data is sourced from CMS Open Data at CERN.

---

## Author

VIKAS SIDHU
Theoretical Physics
