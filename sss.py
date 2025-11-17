
import requests

def consultar_cpf(cpf, api_key):
    url = f"https://api.cpfhub.io/cpf/{cpf}" 
    headers = {
  'x-api-key': f'{api_key}'
               }
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()  
        data = response.json()
    except requests.exceptions.RequestException as e:
        print(f"Erro na requisição: {e}")
        return
    except ValueError:
        print("Resposta não é JSON válida.")
        return

    if data.get('status') == 'success':
        print("Consulta realizada com sucesso:")
        print(f"**Nome**: {data['nome']}")
        print(f"**Data de Nascimento**: {data['data_nascimento']}")
        print(f"**Situação Cadastral**: {data['situacao_cadastral']}")
        print(f"**Órgão Emissor**: {data['orgao_emissor']}")
        print(f"**UF Emissor**: {data['uf_emissor']}")
        print(f"**Data Emissão**: {data['data_emissao']}")
    else:
        print("Erro ao consultar o CPF:")
        print(data.get('message', 'Erro desconhecido'))

api_key = '123456789'
cpf = '123456789'
consultar_cpf(cpf, api_key)

