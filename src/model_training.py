import pandas as pd
from tensorflow import keras
from tensorflow.keras import layers
from sklearn.model_selection import train_test_split

df = pd.read_csv("data/processed_features.csv")

print(df.columns)

x = df.drop(columns=["label", "ip.src", "ip.dst"], errors="ignore")
y = df["label"]

x = x.apply(pd.to_numeric, errors="coerce")
x = x.fillna(0) 

x_train, x_test,y_train, y_test = train_test_split(
    x,
    y,
    test_size=0.2,
    random_state=42
)

model= keras.Sequential([
    layers.Dense(64, activation="relu", input_shape=(x_train.shape[1], )),
    layers.Dense(32, activation="relu"),
    layers.Dense(1, activation="sigmoid")
])

model.compile(
    optimizer="adam",
    loss="binary_crossentropy",
    metrics=["accuracy"]
)

model.fit(x_train, y_train, epochs=10, batch_size=32)

model.save("models/network_model.keras")

# model is trained, now we just need to generate report using scrappy