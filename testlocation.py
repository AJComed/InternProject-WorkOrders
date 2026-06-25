from pathlib import Path

# folder path
folder_path = Path(r"\\exelonds\comedshare\CIR\NERC\PRC-005")

if not folder_path.exists():
    print("Folder not found")
else:
    print("Folder exists")
    for i, entry in enumerate(sorted(folder_path.iterdir()), 1):
        print(f"{i:2}. {entry.name}")

