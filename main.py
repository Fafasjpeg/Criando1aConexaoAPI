from flask import Flask, jsonify, render_template
import requests
from datetime import datetime

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home(): 
    api_key = "01fdef29cd6f5ba086b63361"
    api_url = f'https://v6.exchangerate-api.com/v6/{api_key}/latest/USD'
    response = requests.get(api_url)
    
    if response.status_code == 200:
        data = response.json()
        cotacaoreal = data['conversion_rates']['BRL']
        lastdate = data['time_last_update_utc']
        
        #formatacao da data
        lastdate_obj = datetime.strptime(lastdate, "%a, %d %b %Y %H:%M:%S %z")
        lastdate_formatada = lastdate_obj.strftime("%d/%m/%Y %H:%M")
    
    return render_template('index.html', cotacaoreal=cotacaoreal, lastdate=lastdate_formatada)
    
if __name__ == '__main__':
    app.run(debug=True)
    
    
