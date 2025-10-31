def flipHorizontal(pixelData):
    return [row[::-1] for row in pixelData]

def adjustBrightness(pixelData, brightnessValue):
    return [[pixel + brightnessValue for pixel in row] for row in pixelData]

def rotateNinetyDegrees(pixelData):
    rows, cols = len(pixelData), len(pixelData[0])
    return [[pixelData[rows - 1 - r][c] for r in range(rows)] for c in range(cols)]

class Image:
    def __init__(self, pixelData):
        self.pixelData = pixelData

    def getCopy(self):
        return [row[:] for row in self.pixelData]

    def applyTransformation(self, transformationFunc):
        self.pixelData = transformationFunc(self.getCopy())

    def show(self):
        for row in self.pixelData:
            print(row)
        print()

class AugmentationPipeline:
    def __init__(self):
        self.steps = []  

    def addStep(self, transformFunc):
        self.steps.append(transformFunc)

    def processImage(self, originalImage):
        results = []
        for func in self.steps:
            imgCopy = Image(originalImage.getCopy())
            imgCopy.applyTransformation(func)
            results.append(imgCopy)
        return results

if __name__ == "__main__":
    
    originalPixels = [
        [10, 20, 30],
        [40, 50, 60]
    ]

    print("Original Image:")
    img = Image(originalPixels)
    img.show()
    pipeline = AugmentationPipeline()
    pipeline.addStep(flipHorizontal)
    pipeline.addStep(lambda data: adjustBrightness(data, 20))   # using lambda for brightness
    pipeline.addStep(rotateNinetyDegrees)
    augmentedImages = pipeline.processImage(img)

    for i, augmented in enumerate(augmentedImages, start=1):
        print(f"Transformed Image {i}:")
        augmented.show()
