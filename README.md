# Planejador de Eventos do IFConecta

Aplicação em Python, executada no terminal, para gerenciar eventos do **IFConecta** (evento sistêmico do IFB). Os eventos ficam apenas na memória: ao fechar o programa, a lista é perdida.

## Contexto

Trabalho em dupla desenvolvido no IFB. O código foi dividido em dois módulos, um por integrante. O repositório não indica a disciplina nem o professor.

## Autores

| Autora/Autor | Parte | Arquivo |
| --- | --- | --- |
| Felipe Madison | Estudante A: lógica dos eventos | `estudanteA-feature/funcoes_eventos.py` |
| Anne Sá | Estudante B: menu interativo | `estudanteB-feature/menu.py` |

## Funcionalidades implementadas

- Adicionar evento (ID, nome, data, local, categoria e se já participou). O menu rejeita ID inválido ou repetido, nome vazio e data inválida.
- Listar todos os eventos.
- Buscar evento por nome (por trecho do nome, sem diferenciar maiúsculas de minúsculas).
- Deletar evento por ID.
- Validar data no formato `dd/mm/aaaa`. Datas passadas são aceitas por padrão; a função aceita `permitir_passado=False` para rejeitá-las, mas o menu não usa essa opção.

## Planejado (ainda não implementado)

- Mostrar apenas eventos futuros.
- Filtrar eventos por categoria ou data.
- Marcar um evento existente como "participado" (hoje só dá para informar isso ao criar).
- Gerar relatórios.
- Salvar os eventos em arquivo.

## Como rodar

Requer Python 3.

```bash
python estudanteB-feature/menu.py
```

## Como testar

```bash
pip install pytest ruff
pytest
ruff check .
```

Os testes ficam em `tests/` e cobrem criação, busca (por trecho e exata), remoção e validação de datas. O CI do GitHub Actions roda `ruff` e `pytest` a cada push e pull request na `main`.

## Licença

MIT. Veja o arquivo [LICENSE](LICENSE).
