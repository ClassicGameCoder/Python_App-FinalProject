import gradio as gr
import os

def merging(thelist, left, mid, right):
  pointer1 = mid - left + 1
  pointer2 = right - mid

  tempLeftList = [0] * pointer1
  tempRightList = [0] * pointer2

  for i in range(pointer1):
    tempLeftList[i] = thelist[left + i]
  for j in range(pointer2):
    tempRightList[j] = thelist[mid + j + 1]

  counter1 = 0
  counter2 = 0
  current = left

  while counter1 < pointer1 and counter2 < pointer2:
    if tempLeftList[counter1][1] >= tempRightList[counter2][1]:
      thelist[current] = tempLeftList[counter1]
      counter1 += 1
    else:
      thelist[current] = tempRightList[counter2]
      counter2 += 1
    current += 1

  while counter1 < pointer1:
    thelist[current] = tempLeftList[counter1]
    counter1 += 1
    current += 1
    
  while counter2 < pointer2:
    thelist[current] = tempRightList[counter2]
    counter2 += 1
    current += 1


def mergeSort(arr, left, right):
    if left < right:
        mid = (left + right) // 2

        mergeSort(arr, left, mid)
        mergeSort(arr, mid + 1, right)
        merging(arr, left, mid, right)

    return arr


def check_input(input):
  bus_stations = {}
  for label in input:
    station = label[0]
    pop = label[1]

    if not str(station).strip() or pop is None:
      continue

    bus_stations[str(station).strip()] = int(pop)

  if len(bus_stations) == 0:
    return {"Error": "No input was given"}

  items_list = list(bus_stations.items())
  sorted_items = mergeSort(items_list, 0, len(items_list) - 1)

  return [[station, pop] for station, pop in sorted_items]

demo = gr.Interface(
  fn=check_input,
    inputs=gr.Dataframe(
        headers=["Bus Station Name", "Estimated Crowd Size"],
        datatype=["str", "number"],
        type="array",
        row_count=10,
        col_count=(2, "fixed"),
    ),
    outputs=gr.Dataframe(
      label="Sorted by most to least crowded",
      headers=["Bus Station Name", "Estimated Crowd Size"],
      
    )
)
  

demo.launch(
server_name="0.0.0.0",
server_port=int(os.environ.get("PORT", 7860))
)
