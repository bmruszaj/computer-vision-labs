# Computer Vision Portfolio

This repository contains my coursework and mini-projects from a computer vision course. I mainly worked in Python and Jupyter notebooks, combining classical image processing methods with deep learning models. Each lab includes not only the implementation itself, but also parameter tuning, error analysis, and conclusions drawn from experiments.

## What I learned from the course

- how to design a complete computer vision pipeline: preprocessing, detection, segmentation, postprocessing, and evaluation,
- how to choose the right tool for a given problem: thresholding, histogram operations, segmentation, Hough transform, SIFT, optical flow, and Faster R-CNN,
- how to work with challenging data such as noise, uneven lighting, partial occlusions, fast-moving objects, and video streams,
- how to tune parameters deliberately and explain trade-offs instead of relying on blind grid search,
- how to compare classical computer vision methods with deep learning approaches,
- how to document experiments in a way that clearly shows both the strengths and the limitations of a solution.

## What I built in each lab and what I learned

### Lab 1. Thresholding and basic segmentation

**What I built**

- applied thresholding to grayscale coin images, including a noisy version,
- segmented a color image in HSV space and justified the channel selection,
- extracted text from a non-uniformly illuminated background using Otsu thresholding and local thresholding.

**What I learned**

- how the threshold value affects foreground-background separation,
- why HSV can be more practical than raw RGB for color-based segmentation,
- when local methods outperform global ones, especially under uneven lighting.

### Lab 2. Gradients, Canny, and histogram operations

**What I built**

- computed gradient magnitude and visualized it with the `hot` colormap,
- built an edge detection pipeline using Canny and noise reduction,
- compared edge detection before and after histogram equalization,
- transformed an image histogram into a target distribution to improve object extraction.

**What I learned**

- that edge detection without proper preprocessing is often unstable,
- how smoothing parameters and Canny thresholds affect false edges,
- how histogram-based operations can either improve or reduce object separability.

### Lab 3. Segmentation: superpixels and watershed

**What I built**

- performed image segmentation with SLIC and evaluated superpixel consistency,
- implemented watershed segmentation with different marker initialization strategies,
- compared segmentation approaches on images with different structure and semantics.

**What I learned**

- that segmentation quality depends not only on the algorithm, but also on initialization and parameter choices,
- how critical marker design is in watershed segmentation,
- how to move from low-level regions to a more semantic interpretation of an image.

### Lab 4. Classical object detection and Hough transform

Notebooks: `L4/L4_detekcja.ipynb`, `L4/L4_Hough.ipynb`

**What I built**

- designed a classical pipeline for detecting and segmenting target objects in source images,
- worked with contours, bounding boxes, and connected component filtering to keep only relevant objects,
- detected billiard balls and table rails using edge detection and the Hough transform for lines and circles,
- analyzed failure cases and the impact of parameters on false and redundant detections.

**What I learned**

- how to design a classical CV pipeline around a specific applied problem,
- that the performance of classical methods often depends on strong preprocessing and postprocessing,
- how to tune Hough-based detection in a reasoned way instead of brute-forcing parameters.

### Lab 5. Keypoints, matching, and image stitching

Notebooks: `L5/Lab5_zadania/Lab5.1_zadanie.ipynb`, `L5/Lab5_zadania/Lab5.2_zadanie.ipynb`

**What I built**

- studied how SIFT parameters (`contrastThreshold`, `edgeThreshold`) affect the number and quality of keypoints,
- tested SIFT stability under scale and rotation changes,
- matched keypoints to localize a Coca-Cola can on a tabletop image,
- used geometric transformation and RANSAC to filter incorrect matches,
- built an image stitching workflow on my own photo set.

**What I learned**

- that keypoint quality directly affects later matching and homography estimation,
- how to distinguish strong matches from accidental correspondences,
- why RANSAC is essential when working with real-world outliers,
- what determines whether stitching succeeds: overlap, viewpoint, sharpness, and scene stability.

### Lab 6. Deep learning: Faster R-CNN

Notebook: `L6/Lab6_zadanie.ipynb`

**What I built**

- fine-tuned a Faster R-CNN model on the `Chess Pieces Dataset`,
- analyzed the impact of inference parameters in `RoIHeads`, especially `score_thresh` and `nms_thresh`,
- visualized RPN region proposals and compared them with final predictions,
- studied how proposal-stage NMS affects both detection quality and runtime.

**What I learned**

- how practical fine-tuning of a pretrained detection model works in `torchvision`,
- that detection quality depends not only on training, but also on inference settings,
- how key Faster R-CNN components work together: RPN, proposals, RoIHeads, and NMS,
- how to combine quantitative metrics with visual inspection to better understand model behavior.

### Lab 7. Optical flow, tracking, and motion analysis

Notebooks: `L7/Lab7.1_zadanie.ipynb`, `L7/Lab7.2_zadanie.ipynb`

**What I built**

- computed dense optical flow with Farneback on sports and billiards video clips,
- analyzed how the `winsize` parameter affects motion field stability and detail,
- built object tracking in video with `goodFeaturesToTrack` and `calcOpticalFlowPyrLK`,
- extracted trajectories and estimated object speed from video.

**What I learned**

- the difference between dense and sparse optical flow and when each one is useful,
- that tracking quality depends heavily on feature selection, ROI definition, and handling disappearing objects,
- the limitations of optical flow under high-speed motion and low FPS,
- how to move from pixel displacement to a simple real-world motion estimate.

## Tech stack

- Python
- OpenCV
- scikit-image
- PyTorch
- torchvision
- matplotlib
- Jupyter Notebook

## Repository structure

- `L1`-`L7` - course labs and assignments,
- `dane` - input data and sample assets,
- `requirements.txt` - Python dependencies required to run the notebooks.

## How to run

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook
```

The best place to start is the notebooks in `L1`-`L7`, since each folder focuses on a different computer vision topic.
