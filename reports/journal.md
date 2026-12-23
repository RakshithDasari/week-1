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