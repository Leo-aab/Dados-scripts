import requests

def get_phone_info(phone_number, api_key):
    url = f"http://apilayer.net/api/validate?access_key={api_key}&number={phone_number}&format=1"
    response = requests.get(url)
    data = response.json()

    if data['valid']:
        print("Número de telefone válido.")
        print(f"País: {data['country_name']}")
        print(f"Operadora: {data['carrier']}")
        print(f"Tipo de número: {data['line_type']}")
        print(f"Localização: {data['location']}")
        print(f"Código do país: {data['country_code']}")
        print(f"Código da região: {data['location']}")
        print(f"Número internacional: {data['international_format']}")
    else:
        print("Número de telefone inválido.")

    return data


api_key = '123456789'
phone_number = '123456789'  
phone_info = get_phone_info(phone_number, api_key)