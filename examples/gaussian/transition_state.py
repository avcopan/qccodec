"""Gaussian 16 Opt=TS + Freq: read a finished log of a transition-state search.

The Gaussian codec only decodes. It reads the archive block (``1\\1\\GINC-...\\@``) of the
log's last job step, which must be a frequency job: the geometry it ran at, the SCF
energy, the Cartesian Hessian, the frequencies, and the level of theory and route.

Run it with ``python optimization.py path/to/job.log``. The logs of the RGD1 and
St. John radical datasets (both CC-BY) are ready-made inputs.
"""

import sys
from pathlib import Path

from qcdata import CalcType

from qccodec import get_codec

text = Path(sys.argv[1]).read_text()

# CalcType.optimization decodes the same way.
data = get_codec("gaussian").parse(CalcType.transition_state, stdout=text)

frame = data.frames[0]  # the Freq job's geometry, energy and Hessian
extras = data.extras["gaussian"]
print("Program:", data.provenance.program, data.provenance.program_version)
print("Level of theory:", extras["method"], extras["basis"])
print("Route keywords:", extras["routes"][0])
print("Charge and multiplicity:", frame.structure.charge, frame.structure.multiplicity)
print("Atoms:", frame.structure.symbols)  # geometry in bohr: frame.structure.geometry
print("SCF energy (Hartree):", frame.results.energy)
print("Hessian (Hartree/bohr^2), shape:", frame.results.hessian.shape)
print("Frequencies (cm^-1, imaginary are negative):", extras["frequencies"])
print("Imaginary frequencies:", extras["nimag"])
print("Zero-point energy (Hartree):", extras.get("zero_point_energy"))
assert extras["nimag"] == 1, "a transition state has one imaginary frequency"
