import os
import shutil

class DirectoryManager:
    def __init__(self, path):
        self.path = path

    def createDirectory(self, dirName):
        full_path = os.path.join(self.path, dirName)

        if not os.path.exists(full_path):
            os.makedirs(full_path)
            print(f"Directory '{dirName}' created")
        else:
            print("Directory already exists")

    def changeDirectory(self, dirName):
        new_path = os.path.join(self.path, dirName)

        if os.path.exists(new_path):
            self.path = new_path
            print(f"Changed to {self.path}")
        else:
            print("Directory not found")

    def removeDirectory(self, dirName):
        full_path = os.path.join(self.path, dirName)

        if os.path.exists(full_path):
            shutil.rmtree(full_path)
            print(f"Directory '{dirName}' removed")
        else:
            print("Directory not found")


# RUN CODE
if __name__ == "__main__":
    dm = DirectoryManager(".")

    dm.createDirectory("sample_dir")
    dm.changeDirectory("sample_dir")

    # go back before deleting
    dm.path = "."

    dm.removeDirectory("sample_dir")