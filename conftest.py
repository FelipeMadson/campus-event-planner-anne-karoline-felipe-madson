import sys
from pathlib import Path

# As pastas do projeto têm hífen no nome e não são pacotes importáveis;
# por isso adicionamos a pasta do módulo ao sys.path.
RAIZ = Path(__file__).resolve().parent
sys.path.insert(0, str(RAIZ / "estudanteA-feature"))
