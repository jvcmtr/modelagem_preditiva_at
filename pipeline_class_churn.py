import numpy as np
import pandas as pd
import joblib

from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score
from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

# Não le as variaveis de contants.py para poder mmanter o script independente
DATASET_FILE = "./data/WA_Fn-UseC_-Telco-Customer-Churn.csv"
MODELS_SAVE_FILE = "./models/pipeline.joblib"

# Parametros
RANDOM_STATE = 22
TEST_PROPORTION = 0.2
TEST_C = [0.01, 0.1, 1.0, 10.0]
N_SPLITS = 5

# Mapeamento ativo de colunas. 
# ENUM_COLS foi gerado com print([c for c in x_train.columns if c not in NUMBER_COLS])
NUMBER_COLS = ["tenure", "MonthlyCharges", "TotalCharges"]
ENUM_COLS = [
    'gender', 'SeniorCitizen', 'Partner', 'Dependents', 'PhoneService', 'MultipleLines', 
    'InternetService', 'OnlineSecurity', 'OnlineBackup', 'DeviceProtection', 'TechSupport', 
    'StreamingTV', 'StreamingMovies', 'Contract', 'PaperlessBilling', 'PaymentMethod'
]


def load_dataframe(verbose=True):
    try:
        df = pd.read_csv(DATASET_FILE)
    except Exception as e:
        print(f"ERRO: Falha ao carregar o dataset em '{path}' \n Lembre-se de gerar o dataset executando `python load_dataset.py`. Veja mais detalhes em https://github.com/jvcmtr/modelagem_preditiva_at/blob/main/setup.md")
        raise e
    if verbose:
        print(f"[+] Dataframe carregado com sucesso")
    return df

def clean(df, verbose=True):
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    df["Churn"] = df["Churn"].map({"No": 0, "Yes": 1})

    if verbose:
        print(f"[+] Limpesa dos dados executada com sucesso")
    return df

def stratify(df, verbose=True):
    y = df["Churn"]
    x = df.drop(columns=["Churn", "customerID"], errors="ignore")
    x_train, x_test, y_train, y_test  = train_test_split(
        x,
        y,
        stratify=y,
        test_size=TEST_PROPORTION,
        random_state=RANDOM_STATE,
    )

    if verbose:
        print(f"[+] Estratificação realizada com sucesso")
        print(f"\t- Seed: {RANDOM_STATE}")
        print(f"\t- N casos de treino: {len(x_train)}")
        print(f"\t- N casos de teste: {len(x_test)}")
    
    return x_train, x_test, y_train, y_test 


def build_pipeline(verbose=True):
    n_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ])
    enum_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("ohe", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
    ])

    preprocessor = ColumnTransformer([
        ("n", n_pipe, NUMBER_COLS),
        ("enum", enum_pipe, ENUM_COLS),
    ])

    pipe = Pipeline([
        ("prep", preprocessor),
        ("clf", LogisticRegression(max_iter=1000, random_state=RANDOM_STATE)),
    ])

    if verbose:
        print(f"[+] Pipeline construida com sucesso")
    return pipe

def search_parameters(pipeline, x_train, y_train, verbose=True):
    if verbose:
        print(f"[+] Iniciando busca dos melhores hiperparametros")
    
    param_grid = {
        "prep__n__imputer__strategy": ["median", "mean"],
        "clf__C": TEST_C,
        "clf__class_weight": [None, "balanced"],
    }

    cv = StratifiedKFold(n_splits=N_SPLITS, shuffle=True, random_state=RANDOM_STATE)
    search = GridSearchCV(pipeline, param_grid=param_grid, scoring="f1", cv=cv, n_jobs=-1)
    search.fit(x_train, y_train)

    best_pipeline = search.best_estimator_

    if verbose:
        print(f"[+] Melhores hiperparametros encontrados:")
        for param, value in search.best_params_.items():
            print(f"\t- {param} :{value}")
        print(f"[+] F1 Score (treino): {search.best_params_}")

    return best_pipeline

def test_model(model, x_test, y_test, verbose=True):
    score =  f1_score(y_test, model.predict(x_test))
    if verbose:
        print(f"[+] F1 Score (teste): {score:.4f}")
    return score

def save_model(model):
    joblib.dump(model, MODELS_SAVE_FILE)
    print(f"[+] Modelo salvo em '{MODEL_OUTPUT_PATH}' ")



def main():
    df = load_dataframe()
    df = clean(df)
    x_train, x_test, y_train, y_test = stratify(df)

    pipe = build_pipeline()
    model = search_parameters(pipe, x_train, y_train)

    score = test_model(model, x_test, y_test)
    save_model(model)
    return model
    

if __name__ == "__main__":
    main()
    print("[DONE] Execução finalizada com sucesso")