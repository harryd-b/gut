"""External benchmarks, with cycles and time conventions kept separate."""
from pathlib import Path
import sys
from phase161 import save
from math import pi

year = 365.25*86400
age = 13.8e9*year
h = 6.62607015e-34/1.602176634e-19  # eV s
electron = .51099895069e6
alpha = .0072973525643
ratio = 9.1093837139e-31/2.176434e-8


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    rows = []
    for case,E,t in [('electron_age',electron,age),
                     ('electron_partial_lower_limit',electron,6.6e28*year),
                     ('muon',105.6583755e6,2.1969811e-6),
                     ('tau',1776.93e6,290.3e-15)]:
        nu = E/h
        rows.append([case,E,t,nu,nu*t,2*nu*t,2*pi*nu*t])
        print(*rows[-1])
    save(out,'targets','case energy_eV seconds phase_Hz cycles amplitude_cycles_if_probability Q_if_probability',rows)
    # Mass/charge calibration of the flat winding, independent of the phase hypothesis.
    mu = 2.351886
    ell_sec = alpha*mu*h/(2*pi*electron)
    print('kappa', (ratio/mu)**2/alpha,'ell/c',ell_sec,'age in length units',age/ell_sec)
    print('radial amplitude seconds',ell_sec/.81580824,'radial phase energy / rest',1.3944381/(alpha*mu))
    print('10 micron constant frequency cycles',299792458/1e-5*age)


if __name__=='__main__':
    run(Path(sys.argv[1]))
