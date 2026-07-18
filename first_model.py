import tensorflow as tf

model=tf.keras.Sequential()
model.add(tf.keras.layers.Dense(128,activation='relu'))
model.add(tf.keras.layers.Dense(64,activation='relu'))
model.add(tf.keras.layers.Dense(38,activation='softmax'))
model.summary()
model.compile(
    
        optimizer='Adam',
        loss='categorical_crossentropy',
        metrics=['Accuracy']
    
)