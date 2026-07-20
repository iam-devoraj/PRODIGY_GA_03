# Text Generation with Markov Chains

## Task-03 | Prodigy InfoTech Generative AI Internship

This project was developed as part of my **Generative AI Internship at Prodigy InfoTech**. It implements a simple text generation system using **Markov Chains**, a statistical model that predicts the next word based on previous words in a sequence.

## Features

- Generates text using Markov Chains
- Learns patterns from a text dataset
- Predicts words based on previous word sequences
- Simple command-line interface
- Lightweight and easy to use

## Technologies Used

- Python
- Markovify

## Project Structure

```
PRODIGY_GA_03/
│── data.txt
│── markov_generator.py
│── requirements.txt
│── README.md
└── .gitignore
```

## Installation

Install the required dependency:

```bash
pip install -r requirements.txt
```

## Usage

Run the program using:

```bash
python markov_generator.py
```

Press Enter to generate text or type `exit` to quit.

## Example Output

```
Artificial Intelligence is transforming the world.
```

```
Machine learning enables computers to learn from data.
```

## How It Works

The program reads text from `data.txt` and builds a Markov Chain model. The model learns word transition probabilities and generates new text by predicting the next word based on previous words.

## Acknowledgements

- Prodigy InfoTech
- Markovify Library
