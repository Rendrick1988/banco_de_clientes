Apresentação do projeto (Sistema de cadastro de clientes com Python e SQLite).

🟢 Neste projeto, desenvolvi um sistema simples de cadastro de clientes utilizando Python com SQLite, com o objetivo de simular um cenário real de 
armazenamento e validação de dados. 

🔵 A proposta foi criar uma base estruturada para registrar pessoas físicas e pessoas jurídicas, respeitando regras de negócio e garantindo a integridade das informações desde a entrada até o armazenamento no banco de dados.

🟢 A escolha do SQLite foi estratégica, pois se trata de um banco de dados leve, amplamente utilizado em aplicações locais, protótipos e sistemas de pequeno porte. Isso permite que o projeto seja facilmente executado sem necessidade de configurações complexas, mas ainda assim mantendo conceitos importantes de bancos de dados relacionais.

🔴 Desde o início, me preocupei com a qualidade dos dados. Por isso, implementei validações tanto no código quanto na estrutura da tabela. O sistema diferencia claramente clientes do tipo pessoa física e pessoa jurídica, exigindo CPF ou CNPJ conforme o tipo informado.

🔵 Além disso, os documentos passam por um processo de limpeza e padronização antes de serem 
armazenados, garantindo que todos os registros sigam o mesmo formato interno, independentemente de como o usuário digitou a informação.

🟡 Outro ponto importante foi o cuidado com a integridade do banco de dados. Os campos de CPF e CNPJ possuem restrição de unicidade, evitando cadastros duplicados.
 
🔴 Caso o usuário tente inserir um documento já existente ou informe dados inválidos, o sistema trata o erro de forma controlada, informando o problema sem interromper a execução do programa. 

🟡 Isso demonstra uma preocupação com estabilidade e confiabilidade, mesmo em um projeto simples.
Também implementei uma funcionalidade de listagem organizada dos clientes, separando pessoas físicas e jurídicas, o que facilita a visualização e simula relatórios básicos de um sistema administrativo.

🟢 Ao final da execução, a conexão com o banco é encerrada corretamente, demonstrando atenção ao uso adequado de recursos.

🔴 De forma geral, este projeto reflete minha forma de trabalhar: transformar regras do negócio em lógica de programação, organizar o código de maneira clara, aplicar boas práticas de validação e pensar sempre na manutenção e evolução do sistema. 

🟢 Apesar de ser um projeto de pequeno porte, ele representa uma base sólida que pode ser facilmente expandida para uma aplicação web, uma API ou um sistema maior.