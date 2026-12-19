<div align="center">

# Discord Spam Self-bot

</div>

**Aviso importante:** O uso de Self-bots é contra os Termos de Serviço (ToS) do Discord e pode resultar em medidas disciplinares, incluindo a suspensão ou o encerramento da conta. **Utilize por sua conta e risco.**

### Como funciona?

O código utiliza uma conta de usuário do Discord para enviar mensagens automaticamente em diferentes canais de texto.

O funcionamento é configurado por meio de dois arrays:

- **`msg`**: armazena as mensagens que serão utilizadas pelo código.
- **`chats`**: armazena os IDs dos canais do Discord.

### Exemplos de configuração

**Instale as bibliotecas:**

```cmd
py -3 -m pip install -U discord.py-self
pip install python-dotenv
```


**Array de mensagens (`msg`):**

```python
# Defina abaixo o conteúdo das mensagens que serão utilizadas.
# Você pode adicionar ou remover mensagens dentro do array conforme necessário.
msg = [
    "mensagem1",
    "mensagem2",
    "mensagem3",
    "mensagem4",
    "mensagem5"
]
# Informe abaixo os IDs dos canais de destino.
# Adicione ou remova IDs conforme a quantidade de canais desejada.
chats = [
    "CHANNEL_ID_1",
    "CHANNEL_ID_2",
    "CHANNEL_ID_3",
    "CHANNEL_ID_4",
    "CHANNEL_ID_5"
]
```

### Configuração do arquivo `.env`

Para executar o projeto, crie um arquivo chamado `.env` na raiz do diretório e adicione sua variável de ambiente:

**Exemplo de `.env`:**
#### **Atenção**: Sua token é uma credencial privada. Não a compartilhe com ninguém nem a exponha publicamente.

Caso não tenha o token da sua conta, Execute o código presente no arquivo `copyToken.js` no console do navegador, com sua conta do Discord já logada no site oficial.

```env
TOKEN=sua_token_aqui
```