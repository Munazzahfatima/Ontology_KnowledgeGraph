# Entity2KnowledgeGraph

An end-to-end **NLP-driven knowledge graph pipeline** that transforms unstructured text from **50+ social media websites** into a structured, queryable ontology. This project integrates web scraping, Named Entity Recognition (NER), ontology modeling, and SPARQL-based semantic querying.  

---

## 🚀 Overview

The goal of this project is to extract entities (people, organizations, locations, events, dates, etc.) from scraped social media text, structure them into an ontology, and enable semantic querying. It demonstrates the combination of **Natural Language Processing (NLP)** and **Semantic Web technologies** for knowledge graph construction and analysis.

**Key Phases:**
1. **NER Extraction:** Extract entities using spaCy and save to CSV.  
2. **Ontology Design:** Create classes, relationships, and populate ontology using Protégé and external knowledge sources (e.g., Wikidata/DBpedia).  
3. **Jena Setup:** Load ontology into Apache Jena Fuseki, configure TDB, and SPARQL endpoint.  
4. **Python Interface:** Query knowledge graph programmatically using `SPARQLWrapper`.

---

## 🛠️ Tech Stack

- **Python:** spaCy, pandas, SPARQLWrapper  
- **Ontology Modeling:** Protégé (RDF/OWL)  
- **Triple Store & SPARQL:** Apache Jena Fuseki  
- **Data Sources:** 50+ social media-related websites  

---

## 📝 Features

- Web scraping and preprocessing of social media text  
- NER-based entity extraction (Persons, Organizations, Locations, Dates, etc.)  
- Domain-specific ontology creation with classes and object properties  
- Automated relation mapping using NLP and external knowledge bases  
- SPARQL endpoint for semantic queries  
- Python-based interface for adding entities, querying data, and exploring relationships  

---

## 🔍 Sample SPARQL Queries

- **List all organizations:**  
```
SELECT ?org WHERE { ?org a :Organization. }
```

- **Find people working at Google:**
```sparql
SELECT ?person WHERE { ?person :worksFor :Google. }
```
- **Show locations in California:**
```sparql
SELECT ?loc WHERE { ?loc a :Location; :locatedIn :California. }
```
## 📂 Project Structure
Entity2KnowledgeGraph/
│
├─ data/                  # Scraped text and extracted entities CSV
├─ ontology/              # Protégé OWL/RDF files
├─ python_interface/      # Python scripts using SPARQLWrapper
├─ queries/               # Example SPARQL queries
├─ docs/                  # Phase-wise documentation
└─ README.md
