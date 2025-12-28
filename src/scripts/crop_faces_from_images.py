
# load used libraries
import os
import cv2

import configs.config as config
from ..data.face_cropper import FaceCropper


cropper = FaceCropper()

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

for img_name in os.listdir(input_dir):
    img = cv2.imread(os.path.join(input_dir, img_name))
    face = cropper.crop_face(img)
    
    if face is not None:
        cv2.imwrite(os.path.join(output_dir, img_name), face)
