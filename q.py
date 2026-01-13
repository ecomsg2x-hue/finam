# -*- coding: utf-8 -*-
"""
Created on Sat Jun 24 01:46:38 2017

@author: optimusqp
"""
import requests

code = 'POLY'
e = '.txt'
market = '1'
em = '175924'
e = '.txt'
p = '3'
yf = '2017'
yt = '2017'
month_start = '05'
day_start = '20'
month_end = '06'
day_end = '20'
dtf = '1'
tmf = '1'
MSOR = '1'
mstimever = '0'
sep = '1'
sep2 = '3'
datf = '1'
at = '1'

year_start = yf[2:]
year_end = yt[2:]
mf = (int(month_start.replace('0', ''))) - 1
mt = (int(month_end.replace('0', ''))) - 1
df = (int(day_start.replace('0', ''))) - 1
dt = (int(day_end.replace('0', ''))) - 1


def quotes(code, year_start, month_start, day_start, year_end, month_end, day_end, e, market, em, df, mf, yf, dt, mt, yt, p, dtf, tmf, MSOR, mstimever, sep, sep2, datf, at):
    
    # Формируем URL
    filename = f"{code}_{year_start}{month_start}{day_start}_{year_end}{month_end}{day_end}{e}"
    
    # Параметры запроса
    params = {
        'market': market,
        'em': em,
        'code': code,
        'apply': '0',
        'df': df,
        'mf': mf,
        'yf': yf,
        'from': f"{day_start}.{month_start}.{yf}",
        'dt': dt,
        'mt': mt,
        'yt': yt,
        'to': f"{day_end}.{month_end}.{yt}",
        'p': p,
        'f': filename,
        'e': e,
        'cn': code,
        'dtf': dtf,
        'tmf': tmf,
        'MSOR': MSOR,
        'mstimever': mstimever,
        'sep': sep,
        'sep2': sep2,
        'datf': datf,
        'at': at
    }
    
    # Базовый URL
    url = f"http://export.finam.ru/{filename}"
    
    # Выполняем GET-запрос
    response = requests.get(url, params=params)
    
    # Проверяем успешность запроса
    if response.status_code == 200:
        with open("company_quotes.txt", "w", encoding='utf-8') as f:
            f.write(response.text)
        print("Данные успешно сохранены в company_quotes.txt")
        return True
    else:
        print(f"Ошибка при получении данных: {response.status_code}")
        return False


qq = quotes(code, year_start, month_start, day_start, year_end, month_end, day_end, e, market, em, df, mf, yf, dt, mt, yt, p, dtf, tmf, MSOR, mstimever, sep, sep2, datf, at)
