import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

def gerar_conteudo(subdominio):
    prompt = f"""
    Gere um conteúdo otimizado para SEO para o subdomínio "{subdominio}.serviserv.com".
    O tema deve ser relevante para a palavra-chave "{subdominio}" e atrativo para clientes.
    Use linguagem natural, divida em parágrafos, adicione subtítulos (h2) e otimize para busca no Google.
    """

    client = openai.OpenAI()
    resposta = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "Você é um redator especializado em SEO."},
            {"role": "user", "content": prompt}
        ]
    )
    return resposta.choices[0].message.content

def main():
    subdominios = ["advogado", "dentista"]
    for sub in subdominios:
        conteudo = gerar_conteudo(sub)
        pasta = f"/var/www/{sub}.serviserv.com"
        caminho = f"{pasta}/index.html"
        os.makedirs(pasta, exist_ok=True)
        with open(caminho, "w", encoding="utf-8") as f:
            f.write(conteudo)
        print(f"[✓] Conteúdo gerado para: {sub}.serviserv.com")

if __name__ == "__main__":
    main()
criar script de geração de conteúdo SEO
