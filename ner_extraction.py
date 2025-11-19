import os
import csv
import spacy
from bs4 import BeautifulSoup

nlp = spacy.load("en_core_web_sm")

folder_path = r"D:\FAST_NUCES\5th_Semester\Knowledge_Representation_and_Reasoning\mini_project_2\saved_webpages"

output_csv = "entities.csv"

with open(output_csv, "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["Filename", "Entity", "Label"])

    for file in os.listdir(folder_path):
        if file.endswith(".html"):
            full_path = os.path.join(folder_path, file)

            with open(full_path, "r", encoding="utf-8") as f:
                soup = BeautifulSoup(f, "html.parser")
                text = soup.get_text(" ", strip=True)

            doc = nlp(text)

            for ent in doc.ents:
                writer.writerow([file, ent.text, ent.label_])

print("CSV created")
