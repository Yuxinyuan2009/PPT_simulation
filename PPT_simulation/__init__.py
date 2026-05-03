'''PPT criterion for entanglement detection in two-qubit systems'''

from .PPT_simulation import check_separable, run_entanglement_test

__version__ = '1.0.0'
__all__ = ['check_separable', 'run_entanglement_test']