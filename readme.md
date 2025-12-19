ai_trading_analyzer/
│
├── backend/
│   ├── main.py               # Python engine (price generation + Prolog calls)
│   ├── indicators.py         # RSI + EMA calculations
│   ├── prolog_bridge.py      # Pyswip integration
│   ├── scenarios.py          # Uptrend / Downtrend / Sideways generators
│   ├── data_buffer.py        # Stores price history + signals
│   └── trading.pl            # Prolog logic (support/resistance + signals)
│
├── ui/
│   ├── app.py                # Flask backend
│   ├── templates/
│   │   └── index.html        # TradingView-style chart
│   └── static/
│       ├── chart.js          # JS chart logic
│       ├── style.css         # UI styling
│       └── script.js         # Fetch data + draw signals
│
└── README.md                 # Documentation

step1 
i have made all the folder 


step 2
i  write code in prolog_bridge.py where i write the function to add price in prolog as constand 
also i will give the calculated value of RSi and EMA in prolog


Step 3:
now i will write code in scenirio.py for give the moment in price 
like if uptrend it will move some how up or some how low , basically i want to give a seqental move 


step 4
i write a file which is indicator.py they have mathmetical way of calculating thr price

Step 5 
i will make a file which is Data_buffer where i will write code about list where i am storing the prices and signal which will be displayed 

