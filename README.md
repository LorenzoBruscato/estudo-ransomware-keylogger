# 🛡️ Projeto de Simulação de Ransomware e Keylogger em Python

Este repositório documenta o projeto da DIO "Simulando um Malware de Captura de Dados Simples em Python e Aprendendo a se Proteger". O intuito é demonstrar o funcionamento prático de um ransomware e de um keylogger, além das suas consequências de execução.

---

## ⚠️ Observação

1. Não altere este código para fins maliciosos.
2. Não rode na sua máquina principal.
3. Não me responsabilizo por uso indevido do código.

---

## 🛠️ Tecnologias utilizadas

*   **Python 3**
*   `cryptography.fernet` (Criptografia simétrica para o Ransomware)
*   `pynput` (Captura de teclado para o Keylogger)
*   `smtplib` e `e-mail` (Envio automático de e-mails)
*   `threading` (Execução de tarefas em segundo plano)

---

## 🔒 1. Simulação de ransomware

O script `ransomware.py` criptografa os dados e cria uma mensagem de resgate. Já o `descriptografar.py` foi feito para reverter a execução e restaurar os arquivos.

### Como o código funciona
1. **Geração de Chave:** O script gera uma chave criptográfica (Fernet) e a salva em `chave.key`.
2. **Criptografia:** Ele varre a pasta `teste_files` e criptografa arquivos como `dados_confidenciais.txt` e `senha.txt`.
3. **Mensagem de Resgate:** Cria o arquivo `mensagem_resgate.txt` exigindo um "pagamento" em Bitcoin.
4. **Descriptografia:** O script `descriptografar.py` utiliza a `chave.key` para reverter o processo e restaurar os arquivos originais.

### Execução e captura

- [Dados Originais](images/ransomware_image/01_dados_confidenciais_txt.png)
- [Senhas Originais](images/ransomware_image/02_senha_txt.png)
- [Executando Ransomware](images/ransomware_image/03_executando_o_ransomware.png)
- [Mensagem de Resgate](images/ransomware_image/04_mensagem_de_resgate.png)
- [Chave Criada](images/ransomware_image/05_chave_do_ransomware_criada.png)
- [Senhas Criptografadas](images/ransomware_image/06_senha_txt_criptografada.png)
- [Dados Confidenciais Criptografados](images/ransomware_image/07_dados_confidenciais_txt_criptografados.png)
- [Descriptografando os Arquivos](images/ransomware_image/08_executando_a_descriptografia.png)

---

## ⌨️ 2. Simulação de keylogger

Nessa etapa criamos três versões de Keyloggers.

### 2.1 `keylogger.py` (Console visível)

O script salva os dados capturados no arquivo `log.txt`.

#### Como o código funciona

O script usa a biblioteca `pynput` para escutar o teclado. Ele abre o arquivo `log.txt` no modo de adição (`"a"`) a cada tecla pressionada. 
*   **Teclas normais:** Gravadas diretamente usando `key.char`.
*   **Teclas especiais:** Se a tecla não tiver um caractere (Espaço, Enter, Tab, Backspace, ESC), o código captura o erro `AttributeError` e a converte em texto legível (ex: `" "` para espaço, `"[<]"` para backspace).
*   **Teclas ignoradas:** Shift, Ctrl, Alt e Windows são ignoradas para não poluir o log.

#### Demonstração

Para testar, realizei uma pesquisa no Google, escrevi um rascunho de e-mail e enviei uma mensagem no WhatsApp. No final, o arquivo log.txt mostrou todas as teclas capturadas e gravadas em sequência

#### Execução e captura

- [Executando keylogger.py](images/keylogger_image/keylogger_py/01_executando_o_keylogger_py.png)
- [Busca no Google](images/keylogger_image/keylogger_py/02_busca_no_google.png)
- [E-mail](images/keylogger_image/keylogger_py/03_email.png)
- [WhatsApp](images/keylogger_image/keylogger_py/04_whatsapp.png)
- [Resultado Captura no log](images/keylogger_image/keylogger_py/05_resultado_da_captura_do_keylogger_py.png)

### 2.2 `keylogger.pyw` (Segundo plano)

O código é exatamente o mesmo do `keylogger.py`, mas utiliza a extensão `.pyw`.

#### Como o código funciona

Ao rodar um arquivo `.pyw` no Windows, o sistema operacional o executa usando o `pythonw.exe` (versão do Python voltada para interfaces gráficas). O resultado prático é que o script roda em segundo plano **sem abrir a janela do console**, tornando a execução invisível para o usuário.

#### Demonstração

Repeti o mesmo teste de navegação (Google, e-mail e WhatsApp) com o script rodando em segundo plano. No final, todas as teclas digitadas foram gravadas no arquivo `log.txt`.

> Como eu usei o mesmo arquivo `log.txt` para registrar as teclas em ambos os testes, a imagem "Resultado da captura do log" mostra as teclas registradas nos dois testes.

#### Importante

Para parar a execução do arquivo `pythonw.exe`, certifique-se de que não há um processo do Python rodando no seu gerenciador de tarefas como "Python (32 bits)". Se houver, finalize-o para encerrar a execução dos keyloggers. Você pode ver um exemplo na imagem "Keylogger.pyw no Gerenciador de tarefas".

#### Execução e captura

- [Executando Keylogger.pyw](images/keylogger_image/keylogger_pyw/01_executando_o_keylogger_pyw.png)
- [Busca no Google](images/keylogger_image/keylogger_pyw/02_busca_no_google.png)
- [E-mail](images/keylogger_image/keylogger_pyw/03_email.png)
- [WhatsApp](images/keylogger_image/keylogger_pyw/04_whatsapp.png)
- [Resultado da Captura no log](images/keylogger_image/keylogger_pyw/05_resultado_da_captura_do_keylogger_pyw.png)
- [Keylogger.pyw no Gerenciador de tarefas](images/keylogger_image/keylogger_pyw/06_keylogger_no_Gerenciador_de_Tarefas.png)

### 2.3 `keylogger_email.py` (Envio de dados por e-mail)

Antes de realizar esse teste, certifique-se de que não utilizará seu e-mail pessoal, mas sim um e-mail de teste. Ative a verificação em duas etapas nesse e-mail, gere uma senha de aplicativo no Google ([App Password](https://myaccount.google.com/apppasswords)) e utilize a senha gerada no código.

E no final, mude as suas informações nesta área:

```python
EMAIL_ORIGEM = "seu_email_de_teste@gmail.com"
EMAIL_DESTINO = "seu_email_de_teste@gmail.com"
SENHA_EMAIL = "sua_senha_de_app_aqui"
```

#### Como o código funciona

Em vez de salvar as teclas em um arquivo, este script as armazena na memória (variável `log`). 
*   **Captura:** A função `on_press` concatena os caracteres digitados.
*   **Envio:** A função `enviar_email()` usa o `smtplib` para conectar ao servidor do Gmail e enviar o conteúdo do `log` como corpo de um e-mail.
*   **Timer:** Após o envio, o log é apagado da memória e a função `Timer(60, enviar_email)` agenda uma nova execução para daqui a 60 segundos, criando um ciclo automático de exfiltração.

#### Demonstração

Executei o script e digitei uma anotação no bloco de notas. As imagens abaixo mostram o e-mail recebido com o log exato da digitação.

#### Execução e captura

- [Executando Keylogger E-mail](images/keylogger_image/keylogger_email_py/01_executando_o_keylogger_email_py.png)
- [Bloco de Notas](images/keylogger_image/keylogger_email_py/02_bloco_de_notas.png)
- [E-mail Recebido](images/keylogger_image/keylogger_email_py/03_email_recebido.png)

---

## 🚨 3. Como detectar

### Ransomware

- Arquivos renomeados em massa com extensões estranhas (`.locked`, `.enc`, `.crypt`).
- Nota de resgate: `README.txt`, `HOW_TO_DECRYPT`, `!README!`.
- Pico de I/O de disco e CPU em processo desconhecido.

> Nem sempre o executável terá um nome suspeito. Um ransomware pode utilizar nomes aleatórios ou imitar arquivos e processos legítimos do sistema operacional.

### Keylogger

- Processo pequeno com CPU constante.
- Drivers de teclado desconhecidos ou duplicados.
- Persistência estranha (Run keys, tarefas agendadas, serviços).
- Arquivo de log oculto crescendo em `%APPDATA%` ou `/tmp`.
- **Onde olhar:** Autoruns e Process Explorer (Windows), `lsof /dev/input/*` e `lsmod` (Linux).

> Assim como ransomwares, keyloggers podem utilizar nomes aparentemente legítimos, para enganar os usuários.

---

## 🛡️ 4. Defesa e prevenção

Para nos protegermos contra essas ameaças, algumas medidas são essenciais:

### Contra ransomware

*   **Backups Offline:** Manter cópias de segurança em locais desconectados da rede.
*   **Antivírus e EDR:** Ferramentas que detectam comportamentos anômalos, como a alteração em massa de arquivos.
*   **Evitar clicar ou baixar arquivos desconhecidos:** Não executar arquivos cuja origem você desconhece ou que tenham sido enviados por remetentes suspeitos (e-mail, WhatsApp, sites, etc.).

### Contra keylogger

*   **Antivírus e Firewall:** Ajudam a bloquear scripts maliciosos e a saída de dados não autorizados.
*   **Autenticação Multifator (MFA):** Garante uma validação de identidade fora do sistema comprometido pelo keylogger (ex: celular).
 
---

## 🔎 5. Casos famosos

### Ransomware WannaCry (2017)

O WannaCry é um ransomware com comportamento de worm (cryptoworm) que atingiu mais de 200 mil computadores em cerca de 150 países em maio de 2017, criptografando arquivos em sistemas Microsoft Windows e exigindo resgate em bitcoin.

> Cryptoworm é a combinação de ransomware e worm.
> 
> Ele criptografa os dados como um ransomware convencional, mas também consegue se replicar e se espalhar sozinho pela rede da vítima, infectando outros computadores.

Fonte: [Cloudflare – WannaCry Ransomware](https://www.cloudflare.com/pt-br/learning/security/ransomware/wannacry-ransomware/)


### Keylogger DarkHotel (2014)

DarkHotel é um grupo de ciberespionagem que infectou redes Wi-Fi de hotéis de luxo na Ásia para capturar dados de executivos e autoridades de alto escalão em viagem de negócios.

Fonte: [Kaspersky – DarkHotel: campanha de espionagem em hotéis de luxo da Ásia](https://www.kaspersky.com.br/blog/darkhotel-campanha-de-espionagem-em-hoteis-de-luxo-da-asia/4342/)


---

## 📚 Referências

*   [Python – Documentação Oficial](https://docs.python.org/3/)
*   [Cryptography (Fernet)](https://cryptography.io/en/latest/fernet/)
*   [pynput – Biblioteca de Captura de Teclado](https://pynput.readthedocs.io/en/latest/)
*   [smtplib – Envio de E-mails com Python](https://docs.python.org/3/library/smtplib.html)

---

## ⚙️ Como executar este projeto

### 1. Clone o repositório

```bash
git clone https://github.com/LorenzoBruscato/simulacao-ransomware-keylogger.git
```

### 2. Acesse a pasta do projeto

**Linux:**
```bash
cd simulacao-ransomware-keylogger
```

**Windows (PowerShell):**
```powershell
cd simulacao-ransomware-keylogger
```

### 3. Instale as dependências

**Linux:**
```bash
python3 -m pip install -r requirements.txt
```

**Windows (PowerShell):**
```powershell
py -m pip install -r requirements.txt
```

### 4. Execute os scripts

**Linux:**
```bash
python3 nome_do_arquivo.py
```

**Windows (PowerShell):**
```powershell
py nome_do_arquivo.py
```

> **Atenção:** Execute os testes somente em ambiente controlado.

---

## 👨‍💻 Autor

**Lorenzo Bruscato**

Estudante de Ciência da Computação, interessado em Cibersegurança, infraestrutura e redes de computadores.

**GitHub:** [LorenzoBruscato](https://github.com/LorenzoBruscato)

**Repositório:** [Projeto ransomware keylogger](https://github.com/LorenzoBruscato/projeto-ransomware-keylogger.git)