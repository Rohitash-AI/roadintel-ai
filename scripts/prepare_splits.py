import os
import random
import shutil

def prepare_splits():
    base_dir = 'data/processed/rdd2022_india_sample'
    images_dir = os.path.join(base_dir, 'images')
    labels_dir = os.path.join(base_dir, 'labels')

    # YOLO dataset structure
    dataset_dir = 'data/processed/road_damage_yolo'
    for split in ['train', 'val']:
        os.makedirs(os.path.join(dataset_dir, 'images', split), exist_ok=True)
        os.makedirs(os.path.join(dataset_dir, 'labels', split), exist_ok=True)

    images = [f for f in os.listdir(images_dir) if f.endswith('.jpg')]
    random.seed(42)
    random.shuffle(images)

    train_split = int(0.8 * len(images))
    train_imgs = images[:train_split]
    val_imgs = images[train_split:]

    print(f"Total images: {len(images)} | Train: {len(train_imgs)} | Val: {len(val_imgs)}")

    for img_list, split in [(train_imgs, 'train'), (val_imgs, 'val')]:
        for img_name in img_list:
            base_name = os.path.splitext(img_name)[0]
            # Copy image
            src_img = os.path.join(images_dir, img_name)
            dst_img = os.path.join(dataset_dir, 'images', split, img_name)
            shutil.copy(src_img, dst_img)

            # Copy label if exists
            src_lbl = os.path.join(labels_dir, base_name + '.txt')
            dst_lbl = os.path.join(dataset_dir, 'labels', split, base_name + '.txt')
            if os.path.exists(src_lbl):
                shutil.copy(src_lbl, dst_lbl)
            else:
                # Create empty txt for background images if needed
                open(dst_lbl, 'w').close()

    print("Dataset splits created successfully at:", dataset_dir)

if __name__ == '__main__':
    prepare_splits()
