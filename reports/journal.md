## Day 1 (23 Dec 2026)
### Task 1: Box conversion

**Setting up the repo**
I created the repo and put the files in proper folders. The original CSVs are in
fixtures. I did not know this word before. It means fixed sample data for testing,
so I should not change those files.

**pytest.ini**
I had never used this file before. My code is in src and my tests are in tests, so
Python will not find my code on its own. This file is like routing, it tells pytest
to go and look in src.

**Writing the test before the code**
I made test_boxes.py first and kept boxes.py empty. This felt little ulta to me,
because normally I write the code first and then check it. But the intention is that
the test should fail now, since the to_normalized function does not exist yet. If it
passes without any code, then my test itself is wrong.

#### b01 by hand
The b01 answer I will calculate by hand, so that I have
something of my own to check the code against.
I ran python -m pytest before writing any code. It failed with "ImportError: cannot
import name 'to_normalized' from 'boxes'". This was expected, because boxes.py is
still empty. It also shows that pytest.ini is working, as the test could find the file.

#### What normalising means
I first thought this was happening on some grid cell of the image, but it is on the
whole image. Normalising means writing the box as fractions of the image (0 to 1)
and not as pixels, so it stays the same even if the image is resized. YOLO training
labels use this format.
After adding to_normalized, both tests passed (2 passed). This only covers normal
boxes. Broken boxes are not rejected yet, and converting back to pixels is pending.

#### Looping and exception handling
I did not want to write a separate test function for every box, because that is the
same code again and again and we should follow DRY. So I asked whether a loop can be
used. With the LLM's help I got to know about pytest parametrize, which runs one
function for every row of boxes.csv and shows pass or fail for each one separately.

I also felt that we will need some exception handling, because a converter should not
accept any box blindly. The LLM suggested writing the tests first and then the checks

#### NMS and the evaluator
In the beginning I was confused between the evaluator and NMS, because both of them
use IoU. Then I understood that NMS removes duplicate boxes by comparing one
prediction with another, but the evaluator compares each prediction with the ground
truth and only marks it. So we did not add NMS, and an extra box is counted as false
positive.

I learned that IoU is the overlap area divided by the total area of both boxes. The
prediction with higher score gets matched first, and one truth box can be used only
once. From this we get TP, FP and FN, and then precision, recall and F1 at 0.50 and
0.75. If the bottom part of a formula is zero, we write NA.

One thing I did not think of was a box with zero area. Then IoU has to divide by
zero and the code crashes. To handle this, iou now checks first that right is more
than left and bottom is more than top, otherwise it raises ValueError with a clear
message. From this I learned that tests passing does not mean every input is safe.
The evaluator code was written with LLM help and I am still verifying it by hand.

### Task 3: Breaking it on purpose

#### Broken copy test
I copied evaluator.py into a broken folder and changed >= to > in the copy. When I ran
the tests on it, 1 failed and 5 passed. The failed one was the exact threshold test,
because IoU of exactly 0.50 was now counted as FP. After putting >= back, all
evaluator tests passed. My original code and fixtures were not changed. This showed
me that the test can really catch this mistake.
The file in broken/ is left with > on purpose, so the failing test can be shown again.
### Pipeline sketch

#### What I thought, where I went wrong and what I learned
My first idea was that the frame is padded to the size YOLO needs without stretching,
then the model gives boxes and class probabilities, NMS removes the duplicates and
ByteTrack follows each object. The main flow was correct, but I missed some things.
The frame is first resized keeping its shape and only then padded to 640x640. I said
the output is 7 values, but it depends on the number of classes, as YOLOv8 gives 4 box
values and one score for each class. I also mixed up the normalised values. They are
used in the training labels, while the predicted boxes are in pixels of the padded
image. The biggest thing I missed was the last step, that the boxes must be brought
back to the original frame by removing the padding and undoing the scale. For a
640x480 frame there is 80 px padding on top and bottom, so only top and bottom of the
box change.
## Day 2 (24 Dec 2026)

### Dataset selection
I am picking Parcel2D Real for the audit. It has around 400 real parcel images, which
is enough for the 100 image checks, the authors took the photos with their own camera
setup, and the licence is CC BY 4.0. The labels were made semi-automatically, so I
cannot trust them blindly.

My plan is to download it in Colab, run the audit script on the whole dataset, draw 20
overlays and check 5 of them by eye. Then I will write the problems found, a short
class guide and a rejection log. After that I will make the train and test split so
that images with the same background do not go in both.
## Day 2: Checking the dataset

Today I did the data audit on Parcel2D Real in Colab, and honestly first time I was doing this for a vision model. I thought it will be like df.head() and done, but here the data is images and a JSON file, so I had to first understand the folders with all those random looking IDs. In total there are 390 images and 532 boxes. One surprise was that two classes are listed, normal box and damaged box, but damaged box has zero examples, so my model cannot learn damage from this. Also there is no image without a box, and test has 294 images while the paper says 297, which I still don't know why. Code showed no image or box problems, but code only tells if a box is possible, not if it is actually on the parcel, so I saw 5 overlays with my own eyes and all were correct. One had two overlapping boxes and I got doubt whether it counts, but it does because both parcels need their own box. Downloading from Colab also confused me little bit (the download option was hiding in the File menu only). I also saw some new CSV files in reports and was wondering from where they came, turns out my own evaluator had made them on Day 1 only.

### 100 image check
I looked at 100 images with boxes drawn, on indoor plywood, a lift corner and an
outdoor road. I did not find any missing or wrong box. #49 and #91 looked little
suspicious because the boxes were crossing, so I zoomed in. Both were fine. In #49 one
parcel hides part of the other, and in #91 the long parcel is lying diagonally, so its
rectangle takes extra space. I learned that overlapping boxes does not mean wrong labels.

## Day 3: Protecting the evaluation
I grouped near-duplicate images with an 8x8 fingerprint and froze a group-wise split of
273/59/58 at cut-off 3. The leakage check found 0 pairs on the real split and caught a
planted duplicate. Perfect and empty predictions gave the expected scores, and my
evaluator matched pycocotools at IoU 0.5 and 0.75. The split is not perfect: 38 pairs at
distance 4 still cross splits.

## Day 4: Tiny overfit
Today I trained YOLOv8n for the first time, with the LLM as my tutor. First I checked
the GPU and the manifest md5, so I know I am using the frozen split. My file vanished
once because changing to GPU gives a new machine. Then I picked 16 images only from
train, each from a different group, so val and test stay unseen and the images are not
copies. Next I converted the labels to YOLO format with my own to_normalized, and drew
them back on the images, because if labels are wrong the model learns wrong things and
I will keep blaming the model. After that I trained from fresh weights with no
pretrained loading and augmentation off, for max 500 epochs, because the goal was only
to see if it can memorise. I saved the seed and the starting weights md5 so it can be
repeated. Score stayed almost zero till around epoch 100 and I thought something broke,
but it climbed to 1.0. Losses kept falling, with one spike at the start which recovered.
Last I checked predictions with my own evaluator and got 20 TP, 0 FP, 0 FN at both 0.5
and 0.75. I learned that this kind of test checks the pipeline and not the accuracy,
because these are the same images it learned from. The outcome is that the pipeline and
labels work, and full training is still not done.

## Day 5

### Stopping and resuming
Today I checked if training can continue after it stops in between. First I ran 40 epochs straight (Run A). Then I ran it again and stopped it on purpose after epoch 20, and started it again from last.pt (Run B). It continued from epoch 21, and step and learning rate were same as Run A for all 40 epochs. I only compared these two, not the losses or weights. Ultralytics version was 8.4.265 today (Day 4 was 8.4.264) because my version pin did not apply.

### How long full training will take
I ran 3 epochs on 273 train and 59 val images on a T4. Leaving the first one, it was about 9.9 sec per epoch, so 100 epochs should be around 17 minutes. Setup and dataset download are extra. It is only an estimate.

### One thing that went wrong
With cut-off 2 in the split, about half of the 8 pairs I checked across splits were almost the same picture. So the model could have been tested on something it had already seen. I changed the cut-off to 3. Some similar pairs may still be there.

### Pending
Teammate testing is not done yet. I will add the result after they try it.
