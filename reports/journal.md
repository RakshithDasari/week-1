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