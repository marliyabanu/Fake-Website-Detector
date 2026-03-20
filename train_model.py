import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

data = {
    'url_length': [10, 50, 70, 20],
    'dots': [1, 5, 6, 2],
    'https': [1, 0, 0, 1],
    'label': [0, 1, 1, 0]
}

df = pd.DataFrame(data)

X = df[['url_length', 'dots', 'https']]
y = df['label']

model = RandomForestClassifier()
model.fit(X, y)

pickle.dump(model, open("model.pkl", "wb"))