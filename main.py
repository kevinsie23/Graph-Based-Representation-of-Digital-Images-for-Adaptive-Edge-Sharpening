import cv2
import numpy as np
import matplotlib.pyplot as plt
import networkx as nx
import time


# LOAD IMAGE
image = cv2.imread("charlie.png")

if image is None:
    raise Exception("Image not found!")

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

blurred = cv2.GaussianBlur(
    gray,
    (5, 5),
    1.5
)



# TRADITIONAL SHARPENING
traditional_start = time.time()

kernel = np.array([
    [0, -1, 0],
    [-1, 5, -1],
    [0, -1, 0]
])

traditional = cv2.filter2D(
    blurred,
    -1,
    kernel
)

traditional_end = time.time()

traditional_runtime = (
    traditional_end
    - traditional_start
)



# GRAPH BUILDING
height, width = blurred.shape

G = nx.Graph()

build_start = time.time()

for y in range(height):

    for x in range(width):

        intensity = int(blurred[y, x])

        G.add_node(
            (x, y),
            intensity=intensity
        )

        if x < width - 1:

            diff = abs(
                intensity
                - int(blurred[y, x + 1])
            )

            G.add_edge(
                (x, y),
                (x + 1, y),
                weight=diff
            )

        if y < height - 1:

            diff = abs(
                intensity
                - int(blurred[y + 1, x])
            )

            G.add_edge(
                (x, y),
                (x, y + 1),
                weight=diff
            )

build_end = time.time()

graph_build_time = (
    build_end
    - build_start
)


# ADAPTIVE GRAPH SHARPENING
result = blurred.copy().astype(np.int32)

threshold = 20
max_boost = 45
processed_edges = 0

graph_start = time.time()

for (u, v, data) in G.edges(data=True):

    weight = data["weight"]

    if weight > threshold:

        x1, y1 = u
        x2, y2 = v

        processed_edges += 1

        val1 = int(blurred[y1, x1])
        val2 = int(blurred[y2, x2])

        # adaptive boost
        delta = int(
            max_boost
            * weight
            / 255
        )

        if delta < 1:
            delta = 1

        if val1 > val2:

            result[y1, x1] += delta
            result[y2, x2] -= delta

        else:

            result[y1, x1] -= delta
            result[y2, x2] += delta

graph_end = time.time()

graph_runtime = (
    graph_end
    - graph_start
)

result = np.clip(
    result,
    0,
    255
).astype(np.uint8)



# PRINT
print("===================================")
print("IMAGE SIZE")
print(width, "x", height)
print("===================================")

print("NUMBER OF NODES")
print(G.number_of_nodes())

print("NUMBER OF EDGES")
print(G.number_of_edges())

print("NUMBER OF SIGNIFICANT EDGES")
print(processed_edges)

print("===================================")

print("GRAPH BUILD TIME")
print(graph_build_time, "seconds")

print("===================================")

print("TRADITIONAL SHARPENING")
print(traditional_runtime, "seconds")

print("===================================")

print("GRAPH SHARPENING")
print(graph_runtime, "seconds")

print("===================================")



# DISPLAY
plt.figure(figsize=(16,5))

plt.subplot(1,4,1)
plt.imshow(gray, cmap="gray")
plt.title("Original")
plt.axis("off")

plt.subplot(1,4,2)
plt.imshow(blurred, cmap="gray")
plt.title("Blurred")
plt.axis("off")

plt.subplot(1,4,3)
plt.imshow(traditional, cmap="gray")
plt.title("Traditional")
plt.axis("off")

plt.subplot(1,4,4)
plt.imshow(result, cmap="gray")
plt.title("Graph-Based")
plt.axis("off")

plt.tight_layout()
plt.show()