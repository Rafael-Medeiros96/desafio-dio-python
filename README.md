# desafio-dio-python
Projeto em Python com dois módulos: um keylogger educacional (captura de teclado com pynput e envio automático de logs via SMTP) e uma ferramenta de criptografia/descriptografia de arquivos. Desenvolvido para estudos de automação e segurança da informação em ambiente controlado.

Primeiramente, preparei o ambiente, realizando o download das libs do python, necessárias para o desafio:

<img width="853" height="371" alt="2026-12-19_22-39" src="https://github.com/user-attachments/assets/fbd448f9-2d60-49d6-85e5-3e5424336d1d" />

<img width="571" height="255" alt="2026-12-20_01-02" src="https://github.com/user-attachments/assets/38c17538-6ecc-48b9-a4ff-8748a15d3f48" />

<img width="643" height="253" alt="2026-12-20_13-35" src="https://github.com/user-attachments/assets/448956e9-3518-45d9-a128-ffe206baabdd" />


Malware em Python

Primeiro projeto, envolve em criptografia e descriptografia de arquivos, onde desenvolvemos um malware em python capaz de criptografa e descriptografar arquivos:

<img width="299" height="120" alt="image" src="https://github.com/user-attachments/assets/13f3c74e-5b2e-4971-956c-8ee952e5f28c" />


1 - Quando executamos o ransoware.py, os arquivos da pasta test_files ficam criptografados e na mesma pasta, gera um arquivo pedindo bitcoin para descriptografar o conteúdo dos arquivos e também gera para nós a key de descriptografia:

<img width="1875" height="900" alt="image" src="https://github.com/user-attachments/assets/387cdcf3-cd3b-4376-bc6f-de1047689c0b" />

Arquivos criptografados e o Leia Isso:

<img width="1198" height="159" alt="image" src="https://github.com/user-attachments/assets/84310336-f3fc-4a4e-9005-073980c3a278" />

<img width="1194" height="167" alt="image" src="https://github.com/user-attachments/assets/bc67cdb0-4a9e-45c5-a1a9-c6ca5cf49022" />

<img width="920" height="166" alt="image" src="https://github.com/user-attachments/assets/195b2cca-20e9-4ec1-baed-ea42be52e9ad" />


2 - Caso quem sofreu o ataque, pagar o valor em criptomoedas, realizamos a descriptografia rodando o descriptografar.py:

<img width="932" height="137" alt="image" src="https://github.com/user-attachments/assets/56d32d21-842a-4e81-a4e6-b4ce0b6543ac" />

Agora os arquivos foram descriptografados, através da key gerada pela primeira execução do ransoware.py:

<img width="215" height="77" alt="image" src="https://github.com/user-attachments/assets/b97405a5-a57d-40a3-8f22-ef678f751c8d" />

<img width="894" height="184" alt="image" src="https://github.com/user-attachments/assets/2f4ea24b-c738-4aeb-9648-cc243f50e8b0" />

<img width="741" height="169" alt="image" src="https://github.com/user-attachments/assets/f2589f26-bc2a-4248-8f48-11a2285f7cfa" />




Keylogger em Python

Neste desafio realizamos a criação de 2 executáveis em python chamados de keylogger.py(Onde convetermos para pyw para rodar em segundo plano em maquina Windows) e o keylogger_email.py:

<img width="297" height="70" alt="image" src="https://github.com/user-attachments/assets/9df181f2-0e8d-452a-8af0-acc7a3460b93" />

1 - No keylogger.py, logo após preparar o código, convertermos para pyw e quando executamos o mesmo, quando digitamos algo em nossa maquina, podendo ser em navegador, editor de texto, gera um log do que foi digitado pelo usuário:

<img width="463" height="38" alt="image" src="https://github.com/user-attachments/assets/ad6bbe84-c7f4-42b2-a6cd-0c925e81d161" />

<img width="505" height="59" alt="image" src="https://github.com/user-attachments/assets/ea237e13-cb85-4406-afbb-0ceaf1272d6a" />

<img width="547" height="127" alt="image" src="https://github.com/user-attachments/assets/bdd75156-6b6e-4173-a806-b6c30cb474c9" />

<img width="445" height="127" alt="image" src="https://github.com/user-attachments/assets/4a599237-37e0-4a23-916f-ce9d8d5cbf17" />

<img width="284" height="128" alt="image" src="https://github.com/user-attachments/assets/f54c88d7-15b8-4930-bcee-8d4bce149609" />


2 - Agora no keylogger_email.py iremos executar para os dados de digitação coletados pelo keylogger, seja enviado através do email:

<img width="516" height="25" alt="image" src="https://github.com/user-attachments/assets/77cff9fe-0efb-4968-a4c4-b9ebe0810778" />

<img width="387" height="85" alt="image" src="https://github.com/user-attachments/assets/39b237a7-2a18-42da-a333-34eadab250a0" />

<img width="964" height="244" alt="image" src="https://github.com/user-attachments/assets/1ffbbc38-c62e-49fd-9d95-8dfe1b79675a" />

<img width="566" height="255" alt="image" src="https://github.com/user-attachments/assets/e5b3c08d-4020-4dcc-8a23-560932ede8ae" />



Reflexão sobre Defesa
Durante o desenvolvimento deste projeto, ficou claro que o mesmo conhecimento usado para automatizar captura de teclado e criptografia também pode ser usado de forma maliciosa. Por isso, algumas medidas de defesa são essenciais:

Antivírus: soluções modernas detectam comportamentos suspeitos, como hooks de teclado e conexões SMTP incomuns. Manter o antivírus atualizado e fazer varreduras periódicas ajuda a identificar esse tipo de ameaça.

Firewall: controlar o tráfego de saída é importante para evitar exfiltração de dados. Restringir conexões apenas para destinos confiáveis reduz riscos.

Sandboxing: testar esse tipo de código em máquina virtual ou ambiente isolado evita acesso aos dados reais do sistema — foi o que fiz aqui, mantendo tudo em ambiente controlado.

Conscientização do usuário: a maior defesa continua sendo o usuário. Saber reconhecer phishing, evitar programas piratas e usar autenticação em dois fatores reduz muito a chance de infecção por keyloggers.

No fim, segurança não depende só de ferramenta, mas de combinação entre tecnologia, configuração correta e uso consciente. Este projeto tem caráter apenas educacional.
