"""
PaddleOCR Driver Module.

This module provides an implementation of the Captcha driver using PaddleOCR.
The Paddle driver utilizes PaddleOCR to extract text from captcha images.

Note:
    This driver requires the paddlepaddle and paddleocr libraries to be installed.

Classes:
    Paddle: Implementation of the Captcha driver using PaddleOCR.
"""

from paddleocr import PaddleOCR
import itertools
import re
from PIL import Image

from SICAR.drivers.captcha import Captcha


class Paddle(Captcha):
    """
    Implementation of the Captcha driver using PaddleOCR.

    This driver utializes PaddleOCR to extract text from captcha images.

    Note:
        This driver requires the paddlepaddle and paddleocr libraries to be installed.
    """

    def __init__(self):
        """
        Initialize the PaddleOCR instance.

        Note:
            Uses default PaddleOCR configuration for better compatibility.
        """
        self.ocr = PaddleOCR()

    def get_captcha(self, captcha: Image) -> str:
        """
        Extract text from the provided captcha image.

        Parameters:
            captcha (Image): The captcha image.

        Returns:
            str: The extracted text from the captcha.

        Note:
            This method processes the captcha image, improves its quality, and uses PaddleOCR's ocr method to perform
            optical character recognition. The extracted text is then cleaned using regular expressions to remove
            non-alphanumeric characters.
        """
        try:
            print("DEBUG: Starting captcha processing")
            processed_image = self._process_captcha(captcha)
            print("DEBUG: Image processed successfully")
            print(f"DEBUG: Processed image type: {type(processed_image)}")
            print(f"DEBUG: Processed image shape: {processed_image.shape if hasattr(processed_image, 'shape') else 'No shape'}")
            
            result = self.ocr.ocr(processed_image)
            print(f"DEBUG: OCR result type: {type(result)}")
            print(f"DEBUG: OCR result: {result}")
            
            # Handle different result structures
            if not result:
                print("DEBUG: No result")
                return ""
                
            if not result[0]:
                print("DEBUG: Empty first result")
                return ""
                
            first_result = result[0]
            print(f"DEBUG: First result type: {type(first_result)}")
            print(f"DEBUG: First result: {first_result}")
            
            if not first_result or len(first_result) == 0:
                print("DEBUG: Empty first result list")
                return ""
                
            # Try to extract text safely
            try:
                print(f"DEBUG: First result[0]: {first_result[0]}")
                if len(first_result[0]) >= 2:
                    text = first_result[0][1][0]
                    print(f"DEBUG: Extracted text: {text}")
                else:
                    text = ""
                    print("DEBUG: Not enough elements in first result")
            except (IndexError, TypeError) as e:
                print(f"DEBUG: Exception extracting text: {e}")
                text = ""
                
            return re.sub("[^A-Za-z0-9]+", "", text)
        except Exception as e:
            print(f"DEBUG: Error in get_captcha: {e}")
            return ""
