
#load preprocessed data
#build, train, save model
#plot training loss

model.fit(
    X_train,
    Y_train,
    epochs=50,
    batch_size=32,
    validation_split=0.2
)