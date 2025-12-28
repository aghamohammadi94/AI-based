
# load used libraries
import os
import cv2

from ..data.face_cropper import FaceCropper
import configs.config as config


RAW_DIR = config.RAW_IMAGES_DIR
OUTPUT_DIR = config.ORIGINAL_DATASET_DIR

# the directory of images downloaded from the Internet for model training
## downloaded_dataset = './downloads'
input_dir = config.RAW_IMAGES_DIR

# the folder of recognized faces from downloaded images for data collection
## base_dir = './images'
output_dir = config.ORIGINAL_DATASET_DIR
os.makedirs(output_dir, exist_ok=True)

# classification of hijab images
hijab_dir = os.path.join(output_dir, 'hijab')
os.makedirs(hijab_dir, exist_ok=True)

# classification of without hijab images
without_hijab_dir = os.path.join(output_dir, 'without_hijab')
os.makedirs(without_hijab_dir, exist_ok=True)
   
   
   
hijab = []
without_hijab = []

for root, dirs, files in os.walk(downloaded_dataset):
    for file in files:
        
        if file[0:3] == 'yes':
            hijab.append(file)
            
        if file[0:3] == 'no ':
            without_hijab.append(file)


# separating the face from the images
for name in hijab:
    path = os.path.join(downloaded_dataset, name)
    
    
            
# separating the face from the images
for name in without_hijab:
    path = os.path.join(downloaded_dataset, name)                              
                                 

LABEL_MAP = {
    'yes': 'hijab',
    'no': 'without_hijab'
}


def main():
    
    cropper = FaceCropper()
    
    for label_name, output_folder in LABEL_MAP:
        input_dir = os.path.join(RAW_DIR, label_name)
        save_dir = os.path.join(OUTPUT_DIR, output_folder)
        
        
        os.makedirs(save_dir, exist_ok=True)