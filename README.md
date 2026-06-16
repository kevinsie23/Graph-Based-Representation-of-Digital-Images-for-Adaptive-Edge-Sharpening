# Graph-Based-Representation-of-Digital-Images-for-Adaptive-Edge-Sharpening
This project implements a graph-based image sharpening method for grayscale images and compares its performance with a traditional convolution-based sharpening approach.

The project was developed as part of the IF1220 Discrete Mathematics course project.

## Project Structure
```
Graph-Based-Representation-of-Digital-Images-for-Adaptive-Edge-Sharpening/
│
├── main.py
├── requirements.txt
├── README.md
│
└── images/
    ├── charlie_chaplin
    │   ├── charlie_chaplin_original.png
    │   └── charlie_chaplin_result.png
    │
    └── wooden_door
        ├── wooden_door_original.png
        └── wooden_door_result.png
```

## Requirements
Install all dependencies:
```
pip install -r requirements.txt
```

## How To Run
Place the input image in the project directory and update the filename inside main.py

Run:
```
python main.py
```

## Output
The program generates:
1. Original grayscale image
2. Gaussian blurred image
3. Traditional sharpened image
4. Graph-based sharpened image

## Libraries Used
- NumPy
- OpenCV
- NetworkX
- Matplotlib

## Author
Kevin Sie - 13525053  
Informatics Engineering - STEI ITB