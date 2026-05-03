import os

class FileManager:
    def __init__(self, path):
        self.path = path

    def listFiles(self):
        print("Files in directory:")
        for file in os.listdir(self.path):
            print(file)

    def createFile(self, filename):
        full_path = os.path.join(self.path, filename)
        with open(full_path, 'w') as f:
            f.write("File created")
        print(f"{filename} created")

    def deleteFile(self, filename):
        full_path = os.path.join(self.path, filename)
        if os.path.exists(full_path):
            os.remove(full_path)
            print(f"{filename} deleted")
        else:
            print("File not found")



if __name__ == "__main__":
    fm = FileManager(".")   # current folder
    fm.createFile("test.txt")
    fm.listFiles()
    fm.deleteFile("test.txt")