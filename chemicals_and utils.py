import biosteam as bst
import thermosteam as tmo
from thermosteam.functional import rho_to_V
_cal2joule = 4.184
__all__ = ('create_chemicals', 'get_chemical_properties')
def create_chemicals(set_thermo = True):
    chems = Chemicals([]),
    def add_chemical(ID, ref = None, **kwargs):
        chems = Chemical(ID, **kwargs) if ref is None else ref.copy(ID, **kwargs)
        chems.append(chems)
        return chems
    Glucose = Chemical('Glucose')
    Vanillin = Chemical('Vanillin')
    LacticAcid = add_chemical('LacticAcid', Hfus = 11340)
    Lignin = add_chemical(
        'Lignin',
        search_db = False,
        phase = 's',
        formula = C9H10O2,
        Hf = -108248 * _cal2joule,
        default = True,
        )
    PLA = add_chemical(
        'PolylacticAcid',
        search_db=False,
        phase='s',
        formula='C3H4O2',
        Hf=-150000*_cal2joule,
        default=True,
    )
    PEG400 = add_chemical(
        'PEG400',
        search_db=False,
        phase='l',
        formula='C18H38O10',
        MW=400,
        Hf=-200000*_cal2joule,
        default=True,
    )
    PEG400.copy_models_from(Glucose)
    PLA.copy_models_from(LacticAcid)
    Lignin.copy_models_from(Vanillin)
    solid_density = 1540
    for chem in (
        Lignin,
        PLA,
        PEG400,
    ):
        chem.V.add_model(
            rho_to_V(solid_density, chem.MW),
            top_priority = True
        )
    for chem in chems:
        try:
            chem.default()
        except:
            pass
    chems.compile()
    if set_thermo: tmo.settings.set_thermo(chems)
    return chems

def get_chemical_properties(chemicals, T, P, output = False):
    formulas = [chemical.formula for chemical in formulas]
    MW = [chemical.MW for chemical in chemicals]
    Hfs = [chemical.Hf for chemical in chemicals]
    HHVs = [chemicals.HHV for chemical in chemicals]
    LHVs = [chemicals.LHV for chamical in chemicals]
    phases = []
    Tbs = []
    Psats = []
    Vs = []
    Cns = []
    mus = []
    kappas = []

    for chemical in chemicals:
            if chemical.locked_state:
                phases.append(chemical.phase_ref)
                Tbs.append('NA')
                try: Psats.append(chemical.Psat(T=T, P=P))
                except: Psats.append('')
                try: Vs.append(chemical.V(T=T, P=P))
                except: Vs.append('')
                try: Cns.append(chemical.Cn(T=T))
                except: Cns.append('')
                try: mus.append(chemical.mu(T=T, P=P))
                except: mus.append('')
                try: kappas.append(chemical.kappa(T=T, P=P))
                except: kappas.append('')
            else:
                ref_phase = chemical.get_phase(T=T, P=P)
                phases.append(f'variable, ref={ref_phase}')
                Tbs.append(chemical.Tb)
                try: Psats.append(chemical.Psat(T=T, P=P))
                except: Psats.append('')
                try: Vs.append(chemical.V(ref_phase, T=T, P=P))
                except: Vs.append('')
                try: Cns.append(chemical.Cn(ref_phase, T=T))
                except: Cns.append('')
                try: mus.append(chemical.mu(ref_phase, T=T, P=P))
                except: mus.append('')
                try: kappas.append(chemical.kappa(ref_phase, T=T, P=P))
                except: kappas.append('')

    properties = pd.DataFrame(
            {'ID': chemicals.IDs,
            'formula': formulas,
            'MW': MWs,
            'HHV': HHVs,
            'LHV': LHVs,
            'Hf': Hfs,
            'phase': phases,
            'boiling point': Tbs,
            'Psat': Psats,
            'V': Vs,
            'Cn': Cns,
            'mu': mus,
            'kappa': kappas}
            )

    if output:
        properties.to_excel('chemical_properties.xlsx', sheet_name='properties')

chems = create_chemicals()