import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
import pickle

MAX_WORDS = 10000
MAX_LEN = 50

def preprocess_data():
    df = pd.read_csv("data/dataset.csv")

    # Correct column names
    X = df["Text"].astype(str).values
    y = df["Language"].astype(str).values

    le = LabelEncoder()
    y = le.fit_transform(y)

    tokenizer = Tokenizer(num_words=MAX_WORDS)
    tokenizer.fit_on_texts(X)

    X_seq = tokenizer.texts_to_sequences(X)
    X_pad = pad_sequences(X_seq, maxlen=MAX_LEN)

    X_train, X_test, y_train, y_test = train_test_split(
        X_pad, y, test_size=0.2, random_state=42
    )

    # Save tokenizer and encoder
    pickle.dump(tokenizer, open("tokenizer.pkl", "wb"))
    pickle.dump(le, open("label_encoder.pkl", "wb"))

    return X_train, X_test, y_train, y_test, len(le.classes_)
