# Image Processing — FreshTrack CV Pipeline

A computer vision pipeline for fruit image analysis, covering color-based segmentation, image enhancement, noise reduction, morphological operations, edge detection, corner detection, and circle detection.

## Overview

This project explores classical computer vision techniques using OpenCV and Python through a practical fruit-analysis pipeline.

### Key Techniques

- BGR vs RGB color spaces
- HSV color space and channel analysis
- Color-based fruit segmentation
- Histogram analysis
- Global histogram equalization
- CLAHE
- Gaussian, median, and bilateral filtering
- Custom 2D convolution
- Morphological operations
- Canny edge detection
- Harris corner detection
- Hough Circle Transform
- End-to-end image processing pipeline

## Pipeline

```text
Input Images
     ↓
Color Space Analysis
     ↓
Fruit Segmentation
     ↓
Histogram & Enhancement
     ↓
Noise Filtering
     ↓
Morphological Cleanup
     ↓
Edge & Shape Detection
     ↓
Feature Detection
     ↓
Final CV Pipeline
