import torch
import torch.nn as nn
import torch.nn.functional as F

class CIFAR10CNN(nn.Module):
    """
    Convolutional Neural Network for CIFAR-10 classification
    Input: 32x32x3 RGB images
    Output: 10 classes (airplane, automobile, bird, cat, deer, dog, frog, horse, ship, truck)
    """
    def __init__(self):
        super(CIFAR10CNN, self).__init__()
        
        # Convolutional layers
        self.conv1 = nn.Conv2d(3, 32, kernel_size=3, padding=1)
        self.conv2 = nn.Conv2d(32, 64, kernel_size=3, padding=1)
        self.conv3 = nn.Conv2d(64, 128, kernel_size=3, padding=1)
        
        # Batch normalization layers
        self.bn1 = nn.BatchNorm2d(32)
        self.bn2 = nn.BatchNorm2d(64)
        self.bn3 = nn.BatchNorm2d(128)
        
        # Pooling layer
        self.pool = nn.MaxPool2d(2, 2)
        
        # Dropout for regularization
        self.dropout1 = nn.Dropout(0.25)
        self.dropout2 = nn.Dropout(0.5)
        
        # Fully connected layers
        self.fc1 = nn.Linear(128 * 4 * 4, 512)
        self.fc2 = nn.Linear(512, 10)
        
    def forward(self, x):
        # TODO: Implement the forward pass by filling in the operations
        # HINT: Each block should be: conv -> bn -> relu -> pool
        # Use F.relu() for activation and don't forget to apply dropout and flatten
        
        # Block 1: Conv -> BN -> ReLU -> Pool (32x32 -> 16x16)
        x = self.conv1(x)
        x = self.bn1(x)
        x = F.relu(x)
        x = self.pool(x)
        
        # Block 2: Conv -> BN -> ReLU -> Pool (16x16 -> 8x8)
        x = None  # TODO: Apply conv2, bn2, relu, pool
        
        # Block 3: Conv -> BN -> ReLU -> Pool (8x8 -> 4x4)
        x = None  # TODO: Apply conv3, bn3, relu, pool
        
        x = self.dropout1(x)
        
        # Flatten: reshape from (batch, 128, 4, 4) to (batch, 2048)
        x = x.view(-1, 128 * 4 * 4)
        
        # Fully connected layers with dropout
        x = None  # TODO: Apply fc1, relu, dropout2, fc2
        
        return x

# CIFAR-10 class names
CIFAR10_CLASSES = [
    'airplane', 'automobile', 'bird', 'cat', 'deer',
    'dog', 'frog', 'horse', 'ship', 'truck'
]
