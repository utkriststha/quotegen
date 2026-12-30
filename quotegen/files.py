import os


def delete(file_paths):
    for file in file_paths:
        if os.path.exists(file):
            os.remove(file)
        else:
            print("The file does not exist")
