"""
Training script for CIFAR-10 CNN model
Complete the TODOs to train the model and save it for deployment
"""

import torch
import torch.nn as nn
import torch.optim as optim
import torchvision
import torchvision.transforms as transforms
from torch.utils.data import DataLoader
import os
from model import CIFAR10CNN

def train_model(epochs=20, batch_size=128, learning_rate=0.001):
    """Train the CIFAR-10 CNN model"""
    
    # Device configuration
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    print(f"Training on: {device}")
    
    # Data preprocessing with augmentation for training
    transform_train = transforms.Compose([
        transforms.RandomHorizontalFlip(),
        transforms.RandomCrop(32, padding=4),
        transforms.ToTensor(),
        transforms.Normalize((0.4914, 0.4822, 0.4465), (0.2023, 0.1994, 0.2010))
    ])
    
    # Data preprocessing for testing (no augmentation)
    transform_test = transforms.Compose([
        transforms.ToTensor(),
        transforms.Normalize((0.4914, 0.4822, 0.4465), (0.2023, 0.1994, 0.2010))
    ])
    
    # Load CIFAR-10 dataset
    print("Downloading and loading CIFAR-10 dataset...")
    trainset = torchvision.datasets.CIFAR10(
        root='./data', 
        train=True,
        download=True, 
        transform=transform_train
    )
    
    testset = torchvision.datasets.CIFAR10(
        root='./data', 
        train=False,
        download=True, 
        transform=transform_test
    )
    
    trainloader = DataLoader(trainset, batch_size=batch_size, shuffle=True, num_workers=2)
    testloader = DataLoader(testset, batch_size=batch_size, shuffle=False, num_workers=2)
    
    # Initialize model, loss, and optimizer
    model = CIFAR10CNN().to(device)
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=learning_rate)
    scheduler = optim.lr_scheduler.StepLR(optimizer, step_size=7, gamma=0.1)
    
    # Training loop
    print(f"\nStarting training for {epochs} epochs...")
    best_accuracy = 0.0
    
    for epoch in range(epochs):
        model.train()
        running_loss = 0.0
        correct = 0
        total = 0
        
        for i, (inputs, labels) in enumerate(trainloader):
            inputs, labels = inputs.to(device), labels.to(device)
            
            # TODO: Implement the training step
            # HINT: 1. Zero gradients with optimizer.zero_grad()
            # HINT: 2. Forward pass: outputs = model(inputs)
            # HINT: 3. Calculate loss: loss = criterion(outputs, labels)
            # HINT: 4. Backward pass: loss.backward()
            # HINT: 5. Update weights: optimizer.step()
            
            optimizer.zero_grad()
            outputs = None  # TODO: Get model predictions
            loss = None     # TODO: Calculate loss
            # TODO: Backward pass
            # TODO: Update weights
            
            # Statistics
            running_loss += loss.item()
            _, predicted = outputs.max(1)
            total += labels.size(0)
            correct += predicted.eq(labels).sum().item()
            
            if (i + 1) % 100 == 0:
                print(f'Epoch [{epoch+1}/{epochs}], Step [{i+1}/{len(trainloader)}], '
                      f'Loss: {running_loss/100:.4f}, Acc: {100.*correct/total:.2f}%')
                running_loss = 0.0
        
        scheduler.step()
        
        # Validation
        model.eval()
        correct = 0
        total = 0
        with torch.no_grad():
            for inputs, labels in testloader:
                inputs, labels = inputs.to(device), labels.to(device)
                outputs = model(inputs)
                _, predicted = outputs.max(1)
                total += labels.size(0)
                correct += predicted.eq(labels).sum().item()
        
        accuracy = 100. * correct / total
        print(f'\nEpoch {epoch+1} - Test Accuracy: {accuracy:.2f}%\n')
        
        # Save best model
        if accuracy > best_accuracy:
            best_accuracy = accuracy
            torch.save({
                'epoch': epoch,
                'model_state_dict': model.state_dict(),
                'optimizer_state_dict': optimizer.state_dict(),
                'accuracy': accuracy,
            }, 'cifar10_cnn_best.pth')
            print(f'Best model saved with accuracy: {accuracy:.2f}%')
    
    print(f'\nTraining completed! Best accuracy: {best_accuracy:.2f}%')
    print(f'Model saved as: cifar10_cnn_best.pth')

if __name__ == '__main__':
    train_model(epochs=20, batch_size=128, learning_rate=0.001)
