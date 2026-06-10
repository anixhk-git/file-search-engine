import os

def find_txt_files(folder_path):
    txt_files = []

    for root, dirs, files in os.walk(folder_path):
        for file in files:
            if file.endswith(".txt"):
                full_path = os.path.join(root, file)
                txt_files.append(full_path)

    return txt_files

if __name__ == "__main__":
    folder = "sample_files"
    files = find_txt_files(folder)

    print(f"Found {len(files)} text files:\n")
    for f in files:
        print(f)