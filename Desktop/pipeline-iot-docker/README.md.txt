# Pipeline de Dados com IoT e Docker

## 1. Descrição do Projeto

Este projeto foi desenvolvido para a disciplina **Disruptive Architectures: IoT, Big Data e IA**.

O objetivo é construir um pipeline de dados para processar leituras de temperatura geradas por dispositivos IoT. Os dados são carregados a partir de um arquivo CSV, tratados com Python e utilizados para gerar visualizações em um dashboard interativo com Streamlit e Plotly.

O projeto também possui estrutura preparada para armazenamento dos dados em um banco PostgreSQL executado via Docker.

## 2. Tecnologias Utilizadas

- Python
- Pandas
- Streamlit
- Plotly
- SQLAlchemy
- PostgreSQL
- Docker
- Git e GitHub

## 3. Estrutura do Projeto

```text
pipeline-iot-docker/
│
├── data/
│   └── IOT-temp.csv
│
├── docs/
│   ├── previa-dados-dashboard.png
│   ├── grafico-1-media-temperatura.png
│   ├── grafico-2-leituras-por-hora.png
│   ├── grafico-3-maxima-minima-dia.png
│   └── insights-dashboard.png
│
├── sql/
│   └── views.sql
│
├── src/
│   ├── dashboard.py
│   └── process_data.py
│
├── docker-compose.yml
├── requirements.txt
└── README.md
