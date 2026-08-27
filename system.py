import biosteam as bst
import thermosteam as tmo
from flexsolve import aitken_secant, IQ_interpolation
from biosteam import System
from biosteam.process_tools import UnitGroup
from thermosteam import Stream

# import os
# path = os.path.join(os.path.dirname(os.path.realpath(__file__)), '../')
# os.chdir(path)
from BioSteam.cellulose_starch_composite_film import chemicals
from BioSteam.cellulose_starch_composite_film import process_and_units
from BioSteam.cellulose_starch_composite_film import tea_lca

