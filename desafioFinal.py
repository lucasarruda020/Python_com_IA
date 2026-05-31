### Professor pediu um desafio de utilizar IA no python para fazer analises de uma review e retornar um objeto json.

from openai import OpenAI
import json
def contatollm(resenha):
    client_openai = OpenAI(
        base_url="http://127.0.0.1:1234/v1",
        api_key="lm-studio"
    )


    resposta_do_llm = client_openai.chat.completions.create(
        model="google/gemma-3-1b",
        messages=[
            {"role": "system", 
             "content": """você vai receber uma resenha de um livro e em outra lingua e voce retornara um objeto em json com a resenha original, traduzido para PT-br e outro field dizendo se é Positivo, negativo ou neutro,  
              - 'usuario': Nome do usuario que fez a resennha,
              - 'resenha original': A resenha original do usuario,
              - 'resenha traduzida': A resenha traduzida para PT-br,
              - 'Avaliacao': Positivo, Negativo ou Neutro, dependendo do sentimento da resenha original.
        
             """},

            {"role": "user", 
             "content": f"{resenha}"}
        ],
        temperature=0.0
    )
    resposta = resposta_do_llm.choices[0].message.content.replace("```json", "").replace("```", "")
    print(resposta)
    return resposta


def contador_de_resenhas(lista_de_dictionary):
    contador_positivo = 0
    contador_negativo = 0
    contador_neutro = 0
    lista_em_str = []
    
    for dic in lista_de_dictionary:
        if dic['Avaliacao'] == 'Positivo':
            contador_positivo += 1
        elif dic['Avaliacao'] == 'Negativo':
            contador_negativo += 1
        elif dic['Avaliacao'] == 'Neutro':
            contador_neutro += 1

        lista_em_str.append(str(dic))

    textos_unidos = "#####".join(lista_em_str)
    return contador_positivo, contador_negativo, contador_neutro, textos_unidos


lista_de_resenhas = []
lista_de_resenhas_json = []
with open("/Users/lucasarruda/Study/Alura/PyComIA_Avancada/Resenhas_App_ChatGPT.txt", "r") as arquivo:
    for linha in arquivo:
        lista_de_resenhas.append(linha.strip())


for resenha in lista_de_resenhas:
    resposta_json = contatollm(resenha)
    resenha_dict = json.loads(resposta_json)
    print(resenha_dict)
    lista_de_resenhas_json.append(resenha_dict)

pos, neg, neut, textos_unidos = contador_de_resenhas(lista_de_resenhas_json)
print(f"Positivas: {pos}, Negativas: {neg}, Neutras: {neut}")
print(f"Textos unidos:\n{textos_unidos}")