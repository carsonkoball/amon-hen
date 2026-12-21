from . import adp_tracker
from . import blue_list_tracker
from . import diu_pathway_tracker
from . import diu_solution_tracker
from . import dow_parser
from . import fcc_els_parser
from . import fedramp_tracker
from . import fms_parser
from . import ftc_etn_parser
from . import navy_sbir_sttr_parser

HANDLERS = {
    "adp_tracker": adp_tracker,
    "blue_list_tracker": blue_list_tracker,
    "diu_pathway_tracker": diu_pathway_tracker,
    "diu_solution_tracker": diu_solution_tracker,
    "dow_parser": dow_parser,
    "fcc_els_parser": fcc_els_parser,
    "fedramp_tracker": fedramp_tracker,
    "fms_parser": fms_parser,
    "ftc_etn_parser": ftc_etn_parser,
    "navy_sbir_sttr_parser": navy_sbir_sttr_parser,
}
