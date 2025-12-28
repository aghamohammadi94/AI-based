
# load used libraries
import cv2 # to reading images
import mediapipe as mp # to face detection


class FaceCropper:
    
    def __init__(self):
        self.mp_face_detection = mp.solutions.face_detection
        self.face_detection = self.mp_face_detection.FaceDetection(
            model_selection = 1,
            min_detection_confidence=0.5
        )


    def crop_face(self, image):
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        results = self.face_detection.process(image_rgb)
        
        if not results.detections:
            return None
        
        h, w, _ = image.shape
        detection = results.detections[0]
        bbox = detection.location_data.relative_bounding_box
        
        x1 = int(bbox.xmin * w)
        y1 = int(bbox.ymin * h)
        x2 = int((bbox.xmin + bbox.width) * w)
        y2 = int((bbox.ymin + bbox.height) * h)
        
        
        return image[y1:y2, x1:x2]
    
    















'''

# load used libraries
import os
from PIL import Image # to open an image file
import cv2 # to reading images
import mediapipe as mp # to face detection

import configs.config as config


# the directory of images downloaded from the Internet for model training
## downloaded_dataset = './downloads'
downloaded_dataset = config.RAW_IMAGES_DIR

# the folder of recognized faces from downloaded images for data collection
## base_dir = './images'
base_dir = config.ORIGINAL_DATASET_DIR
os.makedirs(base_dir, exist_ok=True)

# classification of hijab images
hijab_dir = os.path.join(base_dir, 'hijab')
os.makedirs(hijab_dir, exist_ok=True)

# classification of without hijab images
without_hijab_dir = os.path.join(base_dir, 'without_hijab')
os.makedirs(without_hijab_dir, exist_ok=True)

# create a Face Detection object
fd = mp.solutions.face_detection.FaceDetection(min_detection_confidence=0.5)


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
    picture = cv2.imread(path)
    
    # convert picture to RGB format
    picture = cv2.cvtColor(picture, cv2.COLOR_BGR2RGB)
    
    # process picture with Face Detection
    result = fd.process(picture)
    
    # get detections attribute from result object
    detections = result.detections
    
    if detections:
            
        # loop over detected faces
        for i, detection in enumerate(detections):
            
            # get bounding box coordinates of face
            ih, iw, ic = picture.shape
            
            # create a border to fit the hijab cover or hair inside the cropped image
            margin = 15
            
            xmin = int(detection.location_data.relative_bounding_box.xmin * iw - margin)
            
            ymin = int(detection.location_data.relative_bounding_box.ymin * ih - margin)
            
            width = int((detection.location_data.relative_bounding_box.xmin + detection.location_data.relative_bounding_box.width) * iw + margin)
            
            height = int((detection.location_data.relative_bounding_box.ymin + detection.location_data.relative_bounding_box.height) * ih + margin)
            
            # diagnosed box around the face
            box = (xmin,ymin,width,height)
            
            img = Image.open(path)
            img = img.convert('RGB')
               
            # cut the face area and save it
            img = img.crop(box)
            img.save(os.path.join(hijab_dir,f'{name[:-4]}{i}.jpg'))
            
            
# separating the face from the images
for name in without_hijab:
    path = os.path.join(downloaded_dataset, name)
    picture = cv2.imread(path)
    
    # convert picture to RGB format
    picture = cv2.cvtColor(picture, cv2.COLOR_BGR2RGB)
    
    # process picture with Face Detection
    result = fd.process(picture)
    
    # get detections attribute from result object
    detections = result.detections
    
    if detections:
            
        # loop over detected faces
        for i, detection in enumerate(detections):
            
            # get bounding box coordinates of face
            ih, iw, ic = picture.shape
            
            # create a border to fit the hijab cover or hair inside the cropped image
            margin = 30
            
            xmin = int(detection.location_data.relative_bounding_box.xmin * iw - margin)
            
            ymin = int(detection.location_data.relative_bounding_box.ymin * ih - margin)
            
            width = int((detection.location_data.relative_bounding_box.xmin + detection.location_data.relative_bounding_box.width) * iw + margin)
            
            height = int((detection.location_data.relative_bounding_box.ymin + detection.location_data.relative_bounding_box.height) * ih + margin)
            
            # diagnosed box around the face
            box = (xmin,ymin,width,height)
            
            img = Image.open(path)
            img = img.convert('RGB')
               
            # cut the face area and save it
            img = img.crop(box)
            img.save(os.path.join(without_hijab_dir,f'{name[:-4]}{i}.jpg'))
'''
