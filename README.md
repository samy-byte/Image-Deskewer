# Image Deskew and Scale Tool

A powerful desktop application for deskewing, scaling, and editing images with an intuitive graphical interface.

![Image Deskew Tool](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## 📸 Features

### Core Functionality
- **📁 Open & Save Images** - Support for PNG, JPG, JPEG, BMP, GIF formats
- **📐 Deskew Image** - Perspective correction using 4-point transformation
- **📏 DPI Adjustment** - Set custom DPI values for print quality
- **📐 Scale Image** - Resize based on physical dimensions (mm)
- **🔍 Zoom** - Interactive zoom in/out (use + and - keys)
- **🪞 Mirroring** - Vertical and horizontal mirror functions
- **📍 Coordinate Display** - Real-time mouse position tracking

### Interface
- **🖱️ Mouse Interactions** - Click to select deskew points
- **📱 Scroll Bars** - Navigate large images
- **⌨️ Keyboard Shortcuts** - Zoom with +/- keys
- **📊 Status Bar** - Real-time image info (resolution, DPI, zoom)

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Windows operating system

### Installation

1. **Clone or download this repository**
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the application:**
   ```bash
   python image_editor.py
   ```

### Alternative: Run as Executable
If you've built the executable:
```
./dist/image_editor.exe
```

## 📖 User Guide

### Opening Images
1. Click **File → Open** or press Ctrl+O
2. Select your image file (PNG, JPG, JPEG, BMP, GIF)
3. The image will display in the main canvas

### Deskewing Images
1. Click **Edit → Deskew**
2. Click 4 points on the image in order:
   - **Top-left corner**
   - **Top-right corner** 
   - **Bottom-right corner**
   - **Bottom-left corner**
3. The image will automatically be corrected

### Changing DPI
1. Click **Edit → Change DPI**
2. Enter the new DPI value (default: 300)
3. Affects print quality when saving

### Scaling Images
1. Click **Edit → Scale**
2. Enter desired width and height in millimeters
3. Image will be resized proportionally based on current DPI

### Zooming
- **Zoom In:** Press `+` key or `=` key
- **Zoom Out:** Press `-` key or `_` key
- Zoom factor is displayed in the title bar

### Mirroring
- **Vertical Mirror:** Flip image top to bottom
- **Horizontal Mirror:** Flip image left to right

### Saving
- **File → Save:** Save to the same location
- **File → Save As:** Choose new location/format

## ⌨️ Keyboard Shortcuts

| Key | Action |
|-----|--------|
| `+` / `=` | Zoom In |
| `-` / `_` | Zoom Out |

## 🛠️ Technical Details

### Dependencies
- **tkinter** - GUI framework (built-in)
- **Pillow (PIL)** - Image processing
- **NumPy** - Numerical operations
- **OpenCV (cv2)** - Computer vision operations

### Supported Formats
- **Input:** PNG, JPG, JPEG, BMP, GIF
- **Output:** PNG, JPEG (with customizable DPI)

### Build Executable

To create a standalone Windows executable:

```bash
# Install PyInstaller
pip install pyinstaller

# Build executable
pyinstaller --onefile --windowed --hidden-import=numpy --hidden-import=numpy.core --hidden-import=numpy.random --hidden-import=PIL --hidden-import=PIL.Image --hidden-import=PIL.ImageTk --hidden-import=PIL.ImageFont --hidden-import=PIL.ImageFilter --hidden-import=PIL.ImageDraw --hidden-import=tkinter --hidden-import=tkinter.filedialog --hidden-import=tkinter.messagebox --hidden-import=tkinter.simpledialog image_editor.py
```

**Note:** For Python 3.13+, use auto-py-to-exe instead:
```bash
pip install auto-py-to-exe
auto-py-to-exe
```

## 🎯 Use Cases

### Document Processing
- Deskew scanned documents
- Adjust DPI for printing
- Resize for specific paper sizes

### Image Correction
- Fix perspective distortion
- Mirror images for printing
- Scale for web use

### Professional Applications
- Architecture plans correction
- Engineering drawings processing
- Print-ready image preparation

## 🔧 Troubleshooting

### Common Issues

**"ModuleNotFoundError: No module named 'cv2'"**
```bash
pip install opencv-python
```

**"ModuleNotFoundError: No module named 'PIL'"**
```bash
pip install pillow
```

**Executable won't run on other computers**
- Ensure all dependencies are included in PyInstaller
- Consider distributing with installer

### Performance Tips
- Large images may be slower to process
- Use lower DPI values for faster processing
- Close other applications to free memory

## 📁 Project Structure

```
image-deskew-tool/
├── image_editor.py      # Main application
├── requirements.txt     # Dependencies
├── README.md           # This file
├── dist/               # Executable builds (generated)
└── build/              # Build files (generated)
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- OpenCV for computer vision capabilities
- Pillow for image processing
- Tkinter for the GUI framework
- NumPy for numerical operations

## 📞 Support

For issues, questions, or contributions:
- Create an issue on GitHub
- Check the troubleshooting section above
- Ensure you're using Python 3.8+ and have all dependencies installed

---

**Built with ❤️ for image processing enthusiasts**