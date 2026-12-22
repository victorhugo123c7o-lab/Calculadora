# ChangeLog

Todas as mudanças deste projeto serão anotadas neste arquivo.

## Versão [3.1.0] - Adicionado Raiz Quadrada e correções - 22/12/26

- Foi adicionado conta de raiz quadrada porém não há um banco de dados á ela.

- Bom Eu resolvi separa-lá do codigo principal por motivos de organização. O codigo dela será possivel ser encontarado em "scr" "raiz_quadrada.py"

### Correções:

- Um bug ocorria ao digitar numeros quebrados por exemplo "2.5".

- A correção foi apenas trocar Int por Float.

- Exponenciação tambem não estava funcionando devido ao meu desatento

- A correção foi apenas trocar "-" por "elevado".

## Versão [2.2.0] -  Correção de 2 bugs - 21/12/26

- Um bug que estava fechando o terminal do windows sozinho foi corrigido.

- O motivo do bug erra porque o terminal do windows fecha automaticamente quando o programa termina.

- Para corrigir isso apenas adicionei uma linha no final que força o sistema esperar o usuario apertar enter para fechar.

- Outro Bug acontecia quando o usuario não digitava nenhum numero em para soma.

- Para corrigir apenas coloquei um try e except que apenas avisa o usuario e não deixa o programa fechar.

## Versão [2.0.0] - Implementação do banco de dados - 21/12/26

- Nesta versão [2.0.0] foi adicionado "Dados.py" é um banco de dados feito para auxiliar o sistema encontrar qual é a operação desejada pelo usuario utilizando split.

- Não há nenhum bug de acordo com meus testes. Estou usando Linux Mint para o desenvolvimento deste projeto, pode haver bugs no windows pois não houve testes nele.

- Possivelmente essa será a versão final.

## Versão [1.0.0] - Calculadora basica - 20/12/26
### Adicionado

- Nesta versão [1.0.0] foi adicionado mais algumas operações como: Multiplicação, divisão e exponenciação.

## Versão [0.0.1] - Estrutura base - 19/12/26
### Adicionado

- Esta versão serve apenas de base para o futuro não possui muitas funcionalidades de uma real calculadora apenas menos e mais.

