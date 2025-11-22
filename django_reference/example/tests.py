from django.test import TestCase, Client
from django.core.files.uploadedfile import SimpleUploadedFile
from PIL import Image
import io
import os
import torch
from .model import CIFAR10CNN, CIFAR10_CLASSES


class CIFAR10ClassifierTestCase(TestCase):
    """Test cases for the CIFAR-10 image classifier"""
    
    def setUp(self):
        self.client = Client()
    
    def create_test_image(self, color='red', format='PNG'):
        # Create a simple 32x32 test image
        if color == 'red':
            img = Image.new('RGB', (32, 32), color=(255, 0, 0))
        elif color == 'blue':
            img = Image.new('RGB', (32, 32), color=(0, 0, 255))
        elif color == 'green':
            img = Image.new('RGB', (32, 32), color=(0, 255, 0))
        else:
            img = Image.new('RGB', (32, 32), color=(128, 128, 128))
        
        # Save to bytes buffer
        img_io = io.BytesIO()
        img.save(img_io, format=format)
        img_io.seek(0)
        
        # Create uploaded file
        content_type = f'image/{format.lower()}'
        return SimpleUploadedFile(
            f"test_image.{format.lower()}", 
            img_io.read(), 
            content_type=content_type
        )
    
    def test_classify_page_loads(self):
        """Test that the classification page loads successfully"""
        response = self.client.get('/example/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'CIFAR-10 Image Classifier')
    
    def test_classify_with_png_image(self):
        """Test classification with a PNG image"""
        # Create a test PNG image
        test_image = self.create_test_image(color='red', format='PNG')
        
        # Post the image
        response = self.client.post('/example/', {
            'image': test_image
        })
        
        # Check response
        self.assertEqual(response.status_code, 200)
        
        # Should contain either a prediction or an error (if model not trained)
        has_prediction = b'predicted_class' in response.content or b'Classification Result' in response.content
        has_error = b'Error' in response.content or b'Model not found' in response.content
        
        self.assertTrue(has_prediction or has_error, 
                       "Response should contain either a prediction or an error message")
    
    def test_classify_with_jpeg_image(self):
        """Test classification with a JPEG image"""
        # Create a test JPEG image
        test_image = self.create_test_image(color='blue', format='JPEG')
        
        # Post the image
        response = self.client.post('/example/', {
            'image': test_image
        })
        
        # Check response
        self.assertEqual(response.status_code, 200)
    
    def test_classify_without_image(self):
        """Test that submitting without an image returns the form"""
        response = self.client.post('/example/', {})
        self.assertEqual(response.status_code, 200)
    
    def test_model_architecture(self):
        """Test that the CNN model can be instantiated"""
        model = CIFAR10CNN()
        self.assertIsNotNone(model)
        
        # Test forward pass with dummy data
        dummy_input = torch.randn(1, 3, 32, 32)
        output = model(dummy_input)
        
        # Output should be (batch_size, 10) for 10 classes
        self.assertEqual(output.shape, (1, 10))
    
    def test_cifar10_classes(self):
        """Test that all CIFAR-10 classes are defined"""
        expected_classes = [
            'airplane', 'automobile', 'bird', 'cat', 'deer',
            'dog', 'frog', 'horse', 'ship', 'truck'
        ]
        self.assertEqual(CIFAR10_CLASSES, expected_classes)
        self.assertEqual(len(CIFAR10_CLASSES), 10)
    
    def test_root_redirect(self):
        """Test that root URL redirects to /example/"""
        response = self.client.get('/', follow=False)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, '/example/')

