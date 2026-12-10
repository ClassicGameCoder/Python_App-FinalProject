# Python_App-FinalProject
## MergeSorting Algorithm
Aiming to sort the shuttle bus stops by estimated crowd size

## Demo video/gif/screenshot of test
<img width="1920" height="930" alt="Gradio - Google Chrome 2026-12-09 11_59_55 PM" src="https://github.com/user-attachments/assets/71e1195a-81cc-46ea-837d-54dcf6c7f26a" />


## Problem Breakdown & Computational Thinking
- Decomposition: first design a system to organize all the elements provided in descending order (greatest to smallest), then output an animation to show the process as well as the result
- Pattern Recognition: split the provided list by two to form new temporary arrays until only one item is stored in each.
- Abstraction: location of the stops can be ignored, stop names simply follow the number it is attached to.
- Algorithm: Use mergesort logic to allow the app to visualize, solve, and display results.

### Flowchart
<img width="960" height="720" alt="Mergesort Flowchart" src="https://github.com/user-attachments/assets/a3857b61-1e1a-4c1c-842f-fb6fedb91d73" />

### Steps to Run
1. Divide list by 2 until 1 element remains
2. Take 2 adjacent lists and merge so that smallest elements are at the end of the new list. Continue until all are one
3. Print output and show process in an animation

## Render Link
https://bus-stop-priority.onrender.com

## Author & AI Acknowledgment
AI was used to gain understanding of how certain functions worked and how to use gradio, as well as for debugging. https://www.geeksforgeeks.org/dsa/merge-sort/ was the main external source used outside of AI.
