import openai

chave_api = ""

openai.api_key = chave_api

def enviar_mensagem(mensagem, lista_mensagens = []):
    
    lista_mensagens.append(
        {"role": "user", "content": mensagem}
    )
    
    resposta = openai.ChatCpmpletion.create(
        model = "[inserir modelo do gpt]"
        messages = lista_mensagens,
    )

    return resposta["choices"][0]["message"]


while True:
    texto = input("Escreva aqui sua mensagem e digite 'sair' para encerrar o chat: ")

    if texto == "sair":
        break
    else:
        resposta = enviar_mensagem(texto, lista_mensagens)
        lista_mensagens.append(resposta)
        print("Chatbot:", resposta["content"])

print(enviar_mensagem(""))