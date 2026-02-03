# 🦋 Projeto: Clusterização de Borboletas com K-Means

Este projeto usa **K-Means (clusterização)** para agrupar espécies de borboletas com base em características como **tamanho, cor dominante, padrão e habitat**.  
A ideia é criar uma análise simples, visual e reutilizável, usando um **CSV com pelo menos 40 espécies**.

---

## ✅ Objetivos

- Criar/usar um dataset (`CSV`) com espécies de borboletas do mundo
- Limpar dados (missing) e preparar variáveis
- Padronizar os dados (StandardScaler)
- Rodar **K-Means com K=3**
- Visualizar clusters e centróides com gráficos de dispersão
- Deixar o código pronto para reaproveitar com outros CSVs futuramente

---

## 📁 Estrutura sugerida

projeto-borboletas-kmeans/
├─ data/
│ └─ borboletas.csv
├─ outputs/
│ ├─ borboletas_clusterizadas.csv
│ └─ graficos/
├─ clusterizacao_borboletas_kmeans.py
└─ README.md


---

## 📄 Dataset (CSV)

O arquivo `borboletas.csv` deve conter as colunas:

- `nome_cientifico`
- `nome_popular`
- `cor_dominante`
- `padrao`
- `tamanho_mm`
- `habitat`

> Observação: para o K-Means, as colunas categóricas precisam ser transformadas (ex.: One-Hot Encoding) ou removidas, dependendo do objetivo do exercício.

---

## 🧰 Tecnologias

- Python 3.10+
- pandas
- numpy
- scikit-learn
- seaborn
- matplotlib
- plotly (opcional, para gráficos interativos)

---

## ▶️ Como executar

1) Instale as dependências:

```bash
pip install pandas numpy scikit-learn seaborn matplotlib plotly
Rode o script:

python clusterizacao_borboletas_kmeans.py
📊 Saídas esperadas
CSV final com clusters atribuídos (ex.: outputs/borboletas_clusterizadas.csv)

Gráficos:

Pairplot (visão geral)

Dispersão com clusters + centróides (2 combinações de variáveis)

💡 Ideias de melhoria (se quiser deixar “projeto de portfólio”)
Testar diferentes valores de K (método do cotovelo / silhouette score)

Criar pipeline com ColumnTransformer (numéricas + categóricas)

Salvar os gráficos automaticamente em outputs/graficos/

Criar uma mini interface (Streamlit) para brincar com K

👤 Autoria
Projeto desenvolvido por Nanna ✨
(Clusterização simples e didática usando K-Means)
