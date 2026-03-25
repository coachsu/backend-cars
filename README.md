# 測試用後端(汽車管理)

以 FatAPI 架設測試用的後端應用程式

## 1️⃣ 安裝套件
建議在虛擬環境中安裝套件

``` bash
pip install -r requirements.txt
```

## 2️⃣ 啟動 FastAPI 伺服器
``` bash
uvicorn cars:app --reload
```

開啟 API 文件:

http://127.0.0.1:8000/docs

基礎網址

http://127.0.0.1:8000

## API 端點

| Method | Endpoint      | Description       |
|--------|--------------|-------------------|
| GET    | /cars        | 取得所有汽車      |
| GET    | /cars/{id}    | 取得單一汽車(以ID)      |
| POST   | /cars        | 新增汽車     |
| PUT    | /cars/{id}   | 取代汽車(以ID)   |
| PATCH  | /cars/{id}   | 更新汽車(以ID)   |
| DELETE | /cars/{id}   | 刪除汽車(以ID)   |


## 專案結構
```text
backend-cars/
├── cars.py             # FastAPI backend
├── requirements.txt    # Frontend UI
└── README.md
```