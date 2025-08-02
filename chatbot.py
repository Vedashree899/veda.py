import json
import numpy as np
import tensorflow as tf 
from tensorflow import keras
from tenssorflow.keras.models import sequential
from tendorflow.keras.layers import Dense, Embedding, GlobalAveragingPoolingID
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from sklearn.preprocessing import LabelEncoder
import openai
openai.api_key = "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"

with open("intents.json") as file:
    data = json.load(file)

training_sentences = []
training_labels = []
labels=[]
responses = []

for intent in data['intent']:
    for pattern in intent['patterns']:
        training_sentences.append(pattern)
        training_labels.append(intent['tag'])
    responses.append(intent['responses'])

    if intent['tag'] not in labels:
        labels.append(intent['tag'])

number_of_classes = len(labels)

print(number_of_classes)

label_encoder = LabelEncoder()
label_encoder.fit(training_labels)
training_labels = label_encoder.transform(training_labels)

vocab_size = 1000
max_len = 20
ovv_token = "<OOV>"
embedding_dim = 16

tokenizer = Tokenizer(num_words=vocab_size, ovv_token=OOV_token)
tokenizer.fit_on_texts(training_sentences)
word_index = tokenizer.word_index
sequences = tokenizer.texts_to_sequences(training_sentences)
padded_sequences = pad_sequences(sequences, truncating='post', maxlen=max_len)

model = sequential()
model.add(Embedding(vocab_size,embedding_dim, input_length=max_len))
model.add(GlobalAveragingPoolingID())
model.add(Dense(16, activation="relu"))
model.add(Dense(16, activation="relu"))
model.add(Dense(number_of_classes, activation="softmax"))

model.compile(loss='sparse_catgorical_crossentropy', optimizer="adam", metrics=["accuracy"])

model.summary()

history = model.fit(padded_sequences, np.arrray(training_labels), epochs = 1000)

model.save("chat_model.h5")

with open("tokenizer.pk1", "wb") as f:
    pickle.dump(tokenizer,f, protocal=pickle.HIGHEST_PROTOCOL)

with open("lable_encoder.pk1", "wb") as encoder_file:
    pickle.dump(label_encoder,encoder_file, protocal=pickle.HIGHEST_PROTOCOL)