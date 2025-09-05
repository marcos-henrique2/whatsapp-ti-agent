import openai
from app import config
import asyncio

# Configuração da chave da API do OpenAI
openai.api_key = config.OPENAI_API_KEY  # Chave da API do OpenAI

async def enviar_mensagem_chatgpt(mensagem: str, ticket_id: int = None, status: str = None) -> str:
    """
    Envia a mensagem para a API do ChatGPT com informações do ticket e retorna a resposta.
    """
    try:
        # Gerar o prompt baseado no tipo de problema do usuário
        if "internet" in mensagem.lower():
            prompt = f"Usuário está enfrentando um problema de conexão com a internet. Qual seria a causa mais comum e como resolver? O status do ticket é: {status if status else 'não informado'}. O número do ticket é: {ticket_id if ticket_id else 'não informado'}."
        elif "impressora" in mensagem.lower():
            prompt = f"Usuário está relatando que a impressora não está imprimindo. O que pode ser feito para resolver esse problema? O status do ticket é: {status if status else 'não informado'}. O número do ticket é: {ticket_id if ticket_id else 'não informado'}."
        elif "excel" in mensagem.lower() or "word" in mensagem.lower():
            prompt = f"Usuário está com dificuldades para abrir o Excel. Quais são as causas mais comuns e soluções possíveis? O status do ticket é: {status if status else 'não informado'}. O número do ticket é: {ticket_id if ticket_id else 'não informado'}."
        elif "lentidão" in mensagem.lower() or "pc" in mensagem.lower():
            prompt = f"Usuário está enfrentando lentidão no computador. O que pode ser feito para melhorar o desempenho? O status do ticket é: {status if status else 'não informado'}. O número do ticket é: {ticket_id if ticket_id else 'não informado'}."
        elif "acessar" in mensagem.lower():
            prompt = f"Usuário não consegue acessar o sistema. O que pode ser feito para resolver o problema de login? O status do ticket é: {status if status else 'não informado'}. O número do ticket é: {ticket_id if ticket_id else 'não informado'}."
        else:
            prompt = f"Usuário está enfrentando o seguinte problema: {mensagem}. O status do ticket é: {status if status else 'não informado'}. O número do ticket é: {ticket_id if ticket_id else 'não informado'}."

        # Definir um timeout de 10 segundos para a requisição
        response = await asyncio.wait_for(
            openai.ChatCompletion.create(
                model="gpt-3.5-turbo",  # ou "gpt-4" se você tiver acesso
                messages=[
                    {"role": "user", "content": prompt}
                ],
                max_tokens=150,  # Limitar o número de tokens para evitar respostas muito longas
                temperature=0.7  # Controlar a criatividade das respostas
            ),
            timeout=10  # Timeout de 10 segundos para a resposta
        )

        # Retorna o conteúdo da resposta
        return response['choices'][0]['message']['content']
    
    except asyncio.TimeoutError:
        return "Desculpe, a resposta está demorando muito. Tente novamente mais tarde."
    
    except Exception as e:
        print(f"Erro ao interagir com o ChatGPT: {e}")
        return "Desculpe, houve um erro ao processar sua solicitação."
