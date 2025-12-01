# Digital Image Processing (DIP) Project

A Python-based image processing project that demonstrates various fundamental digital image processing operations using OpenCV. This project applies multiple image transformations and filters to showcase core DIP techniques.

## 📋 Features

This project implements the following image processing operations:

1. **Grayscale Conversion** - Converts color images to grayscale
2. **Binary Thresholding** - Converts images to binary (black and white) format
3. **Image Resizing** - Resizes images to specified dimensions
4. **Sharpening** - Enhances image edges and details using a sharpening kernel
5. **Smoothing (Gaussian Blur)** - Applies Gaussian blur to reduce noise
6. **Histogram Equalization** - Improves image contrast by equalizing the histogram
7. **Erosion** - Morphological operation that shrinks image objects
8. **Dilation** - Morphological operation that expands image objects

## 🛠️ Technologies Used

- **Python 3.x**
- **OpenCV (cv2)** - For image processing operations
- **NumPy** - For numerical operations and array manipulation
- **Matplotlib** - For visualization (imported but can be used for displaying results)

## 📦 Requirements

Install the required dependencies using pip:

```bash
pip install opencv-python numpy matplotlib
```

Or if you're using a virtual environment:

```bash
pip install -r requirements.txt
```

## 📁 Project Structure

```
dip_project/
│
├── images/              # Input images directory
│   ├── 1003.jpg
│   ├── 1011.jpeg
│   ├── 1014.jpg
│   ├── 1051.jpg
│   ├── 132.jpg
│   ├── 167.jpg
│   ├── 170.jpg
│   └── 308.jpg
│
├── output/              # Processed images output directory
│   ├── 1003_sharpened.jpg
│   ├── 1011_equalized.jpeg
│   ├── 1014_smoothed.jpg
│   ├── 1051_binary.jpg
│   ├── 132_gray.jpg
│   ├── 167_resized.jpg
│   ├── 170_dilated.jpg
│   └── 308_eroded.jpg
│
├── main.py              # Main script with all image processing operations
└── Readme.md            # Project documentation
```

## 🚀 Usage

1. **Prepare your images**: Place input images in the `images/` directory

2. **Run the script**:
   ```bash
   python main.py
   ```

3. **View results**: Processed images will be saved in the `output/` directory

## 📝 Operations Details

### 1. Grayscale Conversion
- **Input**: `images/132.jpg`
- **Output**: `output/132_gray.jpg`
- Converts a color image to grayscale using `cv2.cvtColor()`

### 2. Binary Thresholding
- **Input**: `images/1051.jpg`
- **Output**: `output/1051_binary.jpg`
- Converts image to binary format with threshold value of 127

### 3. Image Resizing
- **Input**: `images/167.jpg`
- **Output**: `output/167_resized.jpg`
- Resizes image to 128x128 pixels

### 4. Sharpening
- **Input**: `images/1003.jpg`
- **Output**: `output/1003_sharpened.jpg`
- Applies a sharpening kernel to enhance image details

### 5. Smoothing (Gaussian Blur)
- **Input**: `images/1014.jpg`
- **Output**: `output/1014_smoothed.jpg`
- Applies Gaussian blur with a 5x5 kernel to reduce noise

### 6. Histogram Equalization
- **Input**: `images/1011.jpeg`
- **Output**: `output/1011_equalized.jpeg`
- Improves image contrast by equalizing the histogram distribution

### 7. Erosion
- **Input**: `images/308.jpg`
- **Output**: `output/308_eroded.jpg`
- Performs morphological erosion with a 5x5 kernel

### 8. Dilation
- **Input**: `images/170.jpg`
- **Output**: `output/170_dilated.jpg`
- Performs morphological dilation with a 5x5 kernel

## 🔧 Customization

To process your own images:

1. Replace images in the `images/` directory with your own
2. Update the file paths in `main.py` to match your image filenames
3. Adjust parameters (threshold values, kernel sizes, etc.) as needed
4. Run the script to generate processed outputs

## 📚 Learning Resources

This project demonstrates fundamental concepts in Digital Image Processing:
- Color space conversions
- Image filtering and enhancement
- Morphological operations
- Histogram processing
- Image transformations

## 👤 Author

Digital Image Processing Project - College Assignment

## 📄 License

This project is for educational purposes.

