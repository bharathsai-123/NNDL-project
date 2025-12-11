from preprocess import preprocess_data
from model import build_model

def train():
    X_train, X_test, y_train, y_test, num_classes = preprocess_data()

    model = build_model(num_classes)
    model.fit(
        X_train, y_train,
        epochs=5,
        batch_size=32,
        validation_data=(X_test, y_test)
    )

    model.save("language_model.h5")
    print("Training complete! Files saved:")
    print(" - tokenizer.pkl")
    print(" - label_encoder.pkl")
    print(" - language_model.h5")

if __name__ == "__main__":
    train()
