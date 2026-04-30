#implementing mini batch using tensor flow

# import tensorflow as tf
# from tensorflow.keras import layers, models
# import numpy as np
# import matplotlib.pyplot as plt

# X_train = np.random.rand(1000, 20)
# y_train = np.random.randint(0, 2, size=(1000, 1))

# model = models.Sequential([
#     layers.Dense(64, activation='relu', input_shape=(20,)),
#     layers.Dense(1, activation='sigmoid')
# ])

# model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])

# class BatchLossHistory(tf.keras.callbacks.Callback):
#     def on_train_batch_end(self, batch, logs=None):
#         self.losses.append(logs['loss'])

#     def on_epoch_begin(self, epoch, logs=None):
#         self.losses = []

# batch_loss_history = BatchLossHistory()

# history = model.fit(X_train, y_train, epochs=10, batch_size=32, callbacks=[batch_loss_history], verbose=1)

# plt.plot(batch_loss_history.losses)
# plt.xlabel('Batch')
# plt.ylabel('Loss')
# plt.title('Mini-Batch Loss per Batch')
# plt.show()



#implementing mini batch in pytorch
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset
import matplotlib.pyplot as plt

X_train = torch.randn(1000, 20)
y_train = torch.randint(0, 2, (1000, 1)).float()

class SimpleNN(nn.Module):
    def __init__(self):
        super(SimpleNN, self).__init__()
        self.fc1 = nn.Linear(20, 64)
        self.fc2 = nn.Linear(64, 1)
    
    def forward(self, x):
        x = torch.relu(self.fc1(x))
        x = torch.sigmoid(self.fc2(x))
        return x

model = SimpleNN()

criterion = nn.BCELoss()
optimizer = optim.Adam(model.parameters(), lr=0.001)

dataset = TensorDataset(X_train, y_train)
train_loader = DataLoader(dataset, batch_size=32, shuffle=True)

batch_losses = []
epochs = 10

for epoch in range(epochs):
    for batch_X, batch_y in train_loader:
        outputs = model(batch_X)
        loss = criterion(outputs, batch_y)
        
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        
        batch_losses.append(loss.item())
    
    print(f"Epoch [{epoch+1}/{epochs}], Loss: {loss.item():.4f}")

plt.plot(batch_losses)
plt.xlabel('Batch')
plt.ylabel('Loss')
plt.title('Mini-Batch Loss per Batch')
plt.show()