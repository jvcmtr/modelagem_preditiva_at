# Guia para o setup do repositorio

### 0. Clone e acesse o repositorio:
```sh
git clone https://github.com/jvcmtr/modelagem_preditiva_at.git
cd modelagem_preditiva_at
```

## 1. Crie e acesse o ambiente virtual:
Crie o ambiente (linux):
```sh
python3 -m venv venv
source venv/bin/activate
```

## 2. Instale as dependencias:
```sh
pip install -r requirements.txt
```

## 3. Importe o dataset:
```sh
python load_dataset.py
```

## 4. Inicialize as variaveis de ambiente:
Crie um arquivo `.env` com base no exemplo fornescido em `.env.example`