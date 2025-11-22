from django.shortcuts import render
from django.http import HttpResponse
from django.core.files.storage import FileSystemStorage
import torch
import torchvision.transforms as transforms
from PIL import Image
import os
from .model import CIFAR10CNN, CIFAR10_CLASSES

def index(request):
    return HttpResponse("Hello, world. You're at the polls index.")

def classify_image(request):
    """Handle image upload and classification"""
    
    if request.method == 'POST' and request.FILES.get('image'):
        # Get uploaded image
        uploaded_file = request.FILES['image']
        
        # Save the uploaded file temporarily
        fs = FileSystemStorage()
        filename = fs.save(uploaded_file.name, uploaded_file)
        file_path = fs.path(filename)
        
        try:
            # Load and preprocess the image
            image = Image.open(file_path).convert('RGB')
            
            # Resize to 32x32 (CIFAR-10 size) and apply transformations
            transform = transforms.Compose([
                transforms.Resize((32, 32)),
                transforms.ToTensor(),
                transforms.Normalize((0.4914, 0.4822, 0.4465), (0.2023, 0.1994, 0.2010))
            ])
            
            image_tensor = transform(image).unsqueeze(0)
            
            # Load the trained model
            device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
            model = CIFAR10CNN().to(device)
            
            # Load model weights
            model_path = os.path.join(os.path.dirname(__file__), 'cifar10_cnn_best.pth')
            if os.path.exists(model_path):
                checkpoint = torch.load(model_path, map_location=device)
                model.load_state_dict(checkpoint['model_state_dict'])
            else:
                return render(request, 'example/classify.html', {
                    'error': 'Model not found. Please train the model first by running train.py'
                })
            
            # TODO: Perform inference to get the predicted class
            # HINT: 1. Set model to eval mode: model.eval()
            # HINT: 2. Use torch.no_grad() context
            # HINT: 3. Move image_tensor to device
            # HINT: 4. Get outputs from model
            # HINT: 5. Apply softmax to get probabilities
            # HINT: 6. Use torch.max to get predicted class and confidence
            
            model.eval()
            with torch.no_grad():
                image_tensor = image_tensor.to(device)
                outputs = None  # TODO: Get model predictions
                probabilities = None  # TODO: Apply softmax to outputs
                confidence, predicted = None, None  # TODO: Get max probability and predicted class
                
            predicted_class = CIFAR10_CLASSES[predicted.item()]
            confidence_score = confidence.item() * 100
            
            # Clean up uploaded file
            fs.delete(filename)
            
            return render(request, 'example/classify.html', {
                'predicted_class': predicted_class,
                'confidence': f'{confidence_score:.2f}',
                'uploaded': True
            })
            
        except Exception as e:
            # Clean up uploaded file
            if fs.exists(filename):
                fs.delete(filename)
            return render(request, 'example/classify.html', {
                'error': f'Error processing image: {str(e)}'
            })
    
    return render(request, 'example/classify.html')

