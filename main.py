import csv
import os
import json
from collections import Counter

def parse_columns(filename):
    names=[]
    math=[]
    science=[]
    english=[]
    with open(filename, 'r') as data:
        reader = csv.DictReader(data)
        for row in reader:
            names.append(row['Name'])
            math.append(row['Math'])
            science.append(row['Science'])
            english.append(row['English'])
    
    return names, math, science, english

def parse_rows(filename):
    names, math, science, english = parse_columns(filename)

    row_lists = {}
    for i in range(len(names)):
        row_lists[i] = [names[i], math[i], science[i], english[i]]
    
    return row_lists

def average(subject_list):
    i_data = [int(s) for s in subject_list]
    total = sum(i_data)
    avg = total/len(i_data)
    return avg

def max_and_min(subject_list):
    i_data = [int(s) for s in subject_list]
    return max(i_data), min(i_data)

def main():
    filename = "student_scores.csv"

    #these lists contain scores across all students
    names=[]
    math=[]
    science=[]
    english=[]
    names, math, science, english = parse_columns(filename)

    rows = {}
    rows = parse_rows(filename)
    print(rows)

    math_2f = f"{average(math):.2f}"
    science_2f = f"{average(science):.2f}"    
    english_2f = f"{average(english):.2f}"   
    print("Max and Min for English:", max_and_min(english)[0])

    maxes = []
    maxes.append(str(max_and_min(math)[0]))
    maxes.append(str(max_and_min(science)[0]))
    maxes.append(str(max_and_min(english)[0]))

    mins = []
    mins.append(str(max_and_min(math)[1]))
    mins.append(str(max_and_min(science)[1]))
    mins.append(str(max_and_min(english)[1]))

    data = {
            "Student's Names " : ", ".join(names),
            "Math Class Average " : math_2f,
            "Science Class Average " : science_2f,
            "English Class Average " : english_2f,
            "Math, Sci, Eng Max " : ", ".join(maxes),
            "Math, Sci, Eng Min " : ", ".join(mins)
        }

    output_file = "scores_summary.json"
    with open(output_file, 'w') as json_file:
        json.dump(data, json_file, indent=4)

    print(json.dumps(data, indent=4))
    return 0

if __name__ == "__main__":
    main()
