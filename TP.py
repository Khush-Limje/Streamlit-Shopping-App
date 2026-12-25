import os

print(os.getcwd())
willDir = os.path.join(os.getcwd(),"CSS")
print("Will Directory:-",willDir)
print(os.listdir(willDir))