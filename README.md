# 🛡️ Malware Analysis Lab: Simulação de Ransomware e Keylogger com Python

## 📌 Sobre o Projeto

Este projeto tem como objetivo estudar e demonstrar, em um ambiente controlado e com fins educacionais, o funcionamento de dois tipos de ameaças digitais: **Ransomware** e **Keylogger**, utilizando a linguagem Python.

Por meio de experimentos práticos, serão explorados conceitos relacionados à criptografia de arquivos, captura de entradas do teclado, exposição de informações e mecanismos de proteção contra atividades maliciosas.

Além da implementação de simulações, o projeto busca desenvolver uma compreensão sobre como essas ameaças funcionam, quais riscos representam para usuários e organizações e quais medidas podem ser adotadas para prevenir incidentes de segurança.

O projeto faz parte dos desafios práticos da formação **Cibersegurança do Zero à Prática**, da Digital Innovation One (DIO), em parceria com o Santander.

## 🎯 Objetivos

- Compreender o funcionamento de um Ransomware.
- Estudar os conceitos de criptografia e descriptografia utilizando Python.
- Entender como funciona um Keylogger.
- Conhecer os riscos relacionados à captura não autorizada de informações.
- Explorar bibliotecas Python utilizadas em estudos de segurança.
- Identificar comportamentos associados a malwares.
- Compreender mecanismos de prevenção, detecção e mitigação.
- Documentar os experimentos e utilizar o GitHub como portfólio técnico.

## 🛠️ Tecnologias e Ferramentas

| Tecnologia | Finalidade |
|---|---|
| Python 3 | Linguagem utilizada nos experimentos. |
| Cryptography (Fernet) | Criptografia e descriptografia de dados ficticios em memoria. |
| Eventos simulados | Demonstração de conceitos de captura sem acessar o teclado real. |
| smtplib | Estudo do funcionamento do envio de e-mails. |
| Visual Studio Code | Ambiente de desenvolvimento. |
| Git e GitHub | Versionamento e documentação do projeto. |

## 🧪 Experimentos Práticos

### 1. Ransomware Simulado

O primeiro experimento aborda o funcionamento de um ransomware, malware que utiliza mecanismos de criptografia para impedir o acesso aos arquivos de uma vítima e, em ataques reais, pode exigir pagamento para sua recuperação.

**Objetivos:**
- Criar dados fictícios para testes.
- Compreender o funcionamento da criptografia simétrica.
- Utilizar a biblioteca Cryptography (Fernet).
- Demonstrar criptografia e recuperação de dados em memória.
- Entender como funciona uma mensagem de resgate em ataques de ransomware.

**Atividades previstas:**
- Geração de conteúdo fictício em memória.
- Simulação de criptografia.
- Descriptografia utilizando a chave correspondente.
- Análise dos riscos relacionados à perda de acesso aos dados.

**Resultados:**
- Status: Implementado para fins didaticos
- Biblioteca: Cryptography (Fernet).
- Evidências: `images/ransomware/`

> ⚠️ A simulação usa somente dados fictícios em memória; não acessa nem altera arquivos do sistema.

### 2. Keylogger Simulado

O segundo experimento tem como objetivo compreender o funcionamento de um Keylogger, programa capaz de registrar entradas realizadas pelo teclado.

Em ataques reais, essa técnica pode ser utilizada para capturar informações sensíveis, como credenciais e dados pessoais, sem o conhecimento do usuário.

**Objetivos:**
- Entender conceitualmente o funcionamento de eventos de teclado.
- Compreender conceitualmente eventos de teclado sem instalar hooks.
- Estudar os riscos relacionados à captura de informações.
- Compreender como dados digitados podem ser expostos.
- Identificar formas de detectar e prevenir esse tipo de ameaça.

**Atividades previstas:**
- Simulação de eventos de teclado inteiramente fictícios.
- Registro local de uma sequência de demonstração predefinida.
- Análise dos riscos de exposição de informações.
- Estudo dos mecanismos de detecção e prevenção.

**Resultados:**
- Status: Implementado para fins didaticos
- Biblioteca: eventos simulados, sem captura real.
- Evidências: `images/keylogger/`

> ⚠️ A demonstração não instala hooks nem captura entradas reais. Ela registra apenas uma sequência fictícia predefinida.

### 3. Estudo de Envio de E-mails com Python

Como complemento ao desafio, será estudado o funcionamento da biblioteca smtplib e sua utilização na comunicação por e-mail.

**Objetivos:**
- Conhecer o funcionamento do protocolo SMTP.
- Entender como Python pode enviar mensagens eletrônicas.
- Estudar os riscos de utilização indevida desse recurso.
- Compreender a importância da proteção de credenciais e informações.

**Resultados:**
- Status: Implementado para fins didaticos
- Biblioteca: smtplib.
- Evidências: `images/email/`

> O experimento utilizará mensagens de teste, sem transmissão de registros de teclado ou informações sensíveis.

## 📚 Conceitos Estudados

**Ransomware**

Tipo de malware que bloqueia o acesso a arquivos ou sistemas, geralmente por meio de criptografia, e pode exigir pagamento para disponibilizar a recuperação dos dados.

**Keylogger**

Programa capaz de registrar entradas realizadas pelo teclado. Quando utilizado de maneira maliciosa, pode comprometer credenciais e informações pessoais.

**Criptografia**

Processo de transformação de informações em um formato protegido, que depende de uma chave adequada para permitir sua recuperação.

**Descriptografia**

Processo inverso da criptografia, permitindo recuperar os dados originais utilizando a chave correspondente.

**SMTP**

Protocolo utilizado para envio de mensagens eletrônicas entre servidores e aplicações.

## 🛡️ Medidas de Prevenção e Defesa

O estudo dessas ameaças permite compreender a importância de boas práticas de segurança da informação.

Principais recomendações:

1. **Antivírus e EDR:** utilizar soluções de segurança capazes de identificar comportamentos maliciosos.
2. **Firewall:** controlar conexões de entrada e saída, reduzindo exposições desnecessárias.
3. **Backups:** manter cópias de segurança atualizadas e isoladas da máquina principal.
4. **Atualizações:** manter sistemas operacionais e aplicações atualizados.
5. **Autenticação multifator:** adicionar uma camada extra de proteção às contas.
6. **Conscientização:** evitar arquivos e links de origem desconhecida.
7. **Privilégio mínimo:** limitar permissões de usuários e aplicações.
8. **Monitoramento:** acompanhar atividades suspeitas e alterações inesperadas nos arquivos.
9. **Sandboxing:** utilizar ambientes isolados para analisar arquivos e comportamentos suspeitos.

## 📁 Estrutura do Projeto

```text
malware-analysis-lab/
│
├── README.md
│
├── ransomware/
│   ├── encrypt.py
│   ├── decrypt.py
│   └── test_files/
│
├── keylogger/
│   ├── keyboard_demo.py
│   └── logs/
│
├── email/
│   └── smtp_demo.py
│
├── images/
│   ├── ransomware/
│   ├── keylogger/
│   └── email/
│
└── docs/
    └── security_analysis.md
```

## 📊 Resultados e Considerações Finais

O desenvolvimento deste laboratório permite compreender como determinadas técnicas utilizadas por malwares podem comprometer a confidencialidade, integridade e disponibilidade das informações.

Através dos experimentos com Python, será possível explorar conceitos de criptografia, captura de entradas do teclado e comunicação por e-mail, relacionando os conhecimentos de programação aos fundamentos da segurança da informação.

Mais do que reproduzir comportamentos de ameaças digitais, o objetivo é desenvolver uma visão defensiva, compreendendo os riscos e identificando estratégias para proteger sistemas, aplicações e dados.

**Status do projeto:** Em desenvolvimento.

## Executar os testes

```powershell
py -m pip install -r requirements.txt
py -m unittest discover -s tests -v
```

Os testes de criptografia usam somente dados em memoria; os eventos de teclado
sao ficticios e o envio SMTP e simulado.

## 👨‍💻 Autor

**Murillo Dias Caetano**

Estudante de Sistemas de Informação | Desenvolvedor em formação | Interesse em Cibersegurança, Python e Segurança da Informação.

- GitHub: https://github.com/mudiass
- LinkedIn: https://www.linkedin.com/in/mudias-dev/

---

*Projeto desenvolvido para fins educacionais como parte da formação Cibersegurança do Zero à Prática, da Digital Innovation One (DIO), em parceria com o Santander.*
