import os
for split in ["train","validation","test"]:
    path = os.path.join("data", split)
    if not os.path.isdir(path):
        print(split, "folder missing")
        continue
    print("---", split, "---")
    for cls in sorted(os.listdir(path)):
        cls_path = os.path.join(path, cls)
        if os.path.isdir(cls_path):
            print(cls, len([f for f in os.listdir(cls_path) if f.lower().endswith((".jpg",".png",".jpeg"))]))
