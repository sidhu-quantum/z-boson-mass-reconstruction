import uproot
# uproot helps python to read the root files
import awkward as ak
import matplotlib.pyplot as plt
import numpy as np
import vector


file = uproot.open("CMS_data.root")
# print(file.keys())


tree = file["Events"]
# print(len(tree.keys()))
# print(tree.keys()[:30])

muon_branches = [b for b in tree.keys() if "recoMuons" in b]
# print(muon_branches[:40])


muon_branches = [
    "recoMuons_muons__RECO.obj.pt_",
    "recoMuons_muons__RECO.obj.eta_",
    "recoMuons_muons__RECO.obj.phi_",
    "recoMuons_muons__RECO.obj.mass_",
    "recoMuons_muons__RECO.obj.pdgId_"
]

muons = tree.arrays(muon_branches, entry_stop=50000, library="ak")

print(muons)

print(ak.num(muons["recoMuons_muons__RECO.obj.pt_"]))

n_muons = ak.num(muons["recoMuons_muons__RECO.obj.pt_"])

two_muon_events = n_muons >= 2
muons = muons[two_muon_events]

pt = muons["recoMuons_muons__RECO.obj.pt_"]
eta = muons["recoMuons_muons__RECO.obj.eta_"]
phi = muons["recoMuons_muons__RECO.obj.phi_"]
mass = muons["recoMuons_muons__RECO.obj.mass_"]
pdgid = muons["recoMuons_muons__RECO.obj.pdgId_"]


# Extract pt branch
pt = muons["recoMuons_muons__RECO.obj.pt_"]

# Flatten (combine all events into one long array)
pt_all = ak.flatten(pt)

# Plot histogram
plt.hist(pt_all, bins=50, range=(0,100))
plt.xlabel("Muon pT (GeV)")
plt.ylabel("Number of muons")
plt.title("Muon Transverse Momentum (0–100 GeV)")
plt.show()

plt.hist(pt_all, bins=50, range=(0,200))
plt.yscale("log")
plt.xlabel("Muon pT (GeV)")
plt.ylabel("Number of muons (log scale)")
plt.title("Muon pT Distribution (log scale)")
plt.show()


vector.register_awkward()

muons = ak.zip(
    {
        "pt": muons["recoMuons_muons__RECO.obj.pt_"],
        "eta": muons["recoMuons_muons__RECO.obj.eta_"],
        "phi": muons["recoMuons_muons__RECO.obj.phi_"],
        "mass": muons["recoMuons_muons__RECO.obj.mass_"],
    },
    with_name="Momentum4D"
)

muons = muons[ak.num(muons) >= 2]


pairs = ak.combinations(muons, 2)
mu1, mu2 = ak.unzip(pairs)

dimuon = mu1 + mu2
mass = ak.flatten(dimuon.mass)


plt.hist(mass, bins=100, range=(0,200))
plt.xlabel("Dimuon Invariant Mass (GeV)")
plt.ylabel("Events")
plt.title("Dimuon Mass Spectrum")
plt.show()

plt.hist(mass, bins=60, range=(80, 100))
plt.xlabel("Dimuon Invariant Mass (GeV)")
plt.ylabel("Events")
plt.title("Zoomed Z Peak Region (80–100 GeV)")
plt.show()


mass_np = np.array(mass)

# restrict to peak window
peak = mass_np[(mass_np > 80) & (mass_np < 100)]

print("Mean mass:", np.mean(peak))
print("Standard deviation:", np.std(peak))

from scipy.optimize import curve_fit

# restrict to peak window
mass_np = np.array(mass)
peak = mass_np[(mass_np > 80) & (mass_np < 100)]

# histogram
counts, bins = np.histogram(peak, bins=40)
bin_centers = (bins[:-1] + bins[1:]) / 2

def gaussian(x, A, mu, sigma):
    return A * np.exp(-(x - mu)**2 / (2 * sigma**2))

# initial guesses
A0 = np.max(counts)
mu0 = np.mean(peak)
sigma0 = np.std(peak)

params, covariance = curve_fit(gaussian, bin_centers, counts, p0=[A0, mu0, sigma0])

A_fit, mu_fit, sigma_fit = params

print("Fitted Z mass:", mu_fit)
print("Fitted sigma:", sigma_fit)


x_fit = np.linspace(80, 100, 1000)

plt.hist(peak, bins=40, alpha=0.6, label="Data")
plt.plot(x_fit, gaussian(x_fit, *params), label="Gaussian Fit")
plt.xlabel("Dimuon Invariant Mass (GeV)")
plt.ylabel("Events")
plt.title("Z → μμ Mass Fit")
plt.legend()
plt.show()


errors = np.sqrt(np.diag(covariance))

print("Fitted Z mass:", mu_fit, "+/-", errors[1])
print("Fitted sigma:", sigma_fit, "+/-", errors[2])



